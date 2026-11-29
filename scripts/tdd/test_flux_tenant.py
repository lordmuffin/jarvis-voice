"""jarvis-live as a Flux tenant (np-home-homelab docs/flux-tenants.md).

The platform repo keeps one stub per channel (clusters/k3s2/tenants/jarvis-live{,-lab}.yaml):
the Namespace, a `flux-tenant` ServiceAccount, the GitRepository `flux-tenant` on this repo and
an entry Kustomization that applies server/deploy/flux/k3s2/<channel>/. Everything below that
entry is this repo's:

- one Flux Kustomization per channel, equal to what the platform's ai-jarvis-live{,-lab}
  apply today (same overlay path, prune, no wait), inside the tenant guardrails: runs as
  flux-tenant, reads only GitRepository/flux-tenant, no cross-namespace refs, timeout <= 5m;
- no Namespace in the overlays: the stub owns it;
- no environment-private value (the owner email) in this public repo: it comes from a
  OnePasswordItem instead of the platform's inline patch;
- the objects absorbed from the platform (PodMonitor, dashboard, the lab's LAN ingest
  Service), applied only through the tenant entry, never by today's platform Kustomizations,
  so nothing has two owners before the swap;
- an egress allowance for every workload but dispatch runs, because the stub adds
  default-deny egress to the namespace.

Run by scripts/tdd/check-deploy.sh (make test-policy). Ported from np-home-homelab tests/tdd/test_jarvis_live_observability.py and
test_jarvis_live_stream_ingest.py, for the parts whose manifests moved here.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import unittest
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
DEPLOY = ROOT / "server/deploy"
FLUX = DEPLOY / "flux/k3s2"
K8S = DEPLOY / "k8s"

# channel -> (tenant namespace, overlay the platform applies today)
CHANNELS = {
    "live": ("jarvis-live", "./server/deploy/k8s/jarvis-live"),
    "lab": ("jarvis-live-lab", "./server/deploy/k8s/jarvis-live-lab"),
}
DISPATCH = "jarvis-dispatch"
MAX_TIMEOUT_S = 300
VIP = "192.168.10.28"

Obj = dict[str, Any]


def kustomize() -> str:
    local = ROOT / ".tools/bin/kustomize"
    if local.exists():
        return str(local)
    found = shutil.which("kustomize")
    if not found:
        raise unittest.SkipTest("kustomize not installed (make tools)")
    return found


def render(path: Path) -> list[Obj]:
    out = subprocess.run(
        [kustomize(), "build", str(path)], capture_output=True, text=True, check=True
    ).stdout
    return [d for d in yaml.safe_load_all(out) if d]


def one(objs: list[Obj], kind: str, name: str | None = None) -> Obj:
    found = [
        o for o in objs if o["kind"] == kind and (name is None or o["metadata"]["name"] == name)
    ]
    if len(found) != 1:
        raise AssertionError(f"expected one {kind} {name or ''}, found {len(found)}")
    return found[0]


def seconds(duration: str) -> int:
    total, units = 0, {"h": 3600, "m": 60, "s": 1}
    for value, unit in re.findall(r"(\d+)([hms])", duration):
        total += int(value) * units[unit]
    return total


def flux_kustomizations(objs: list[Obj]) -> list[Obj]:
    return [
        o
        for o in objs
        if o["kind"] == "Kustomization" and o["apiVersion"].startswith("kustomize.toolkit.fluxcd.io/")
    ]


class Entries(unittest.TestCase):
    """server/deploy/flux/k3s2/<channel>/ is what the platform stub's entry applies."""

    def test_one_entry_per_channel(self) -> None:
        self.assertEqual(
            sorted(p.name for p in FLUX.iterdir() if (p / "kustomization.yaml").exists()),
            sorted(CHANNELS),
        )

    def test_each_channel_applies_todays_overlay(self) -> None:
        for channel, (tenant, overlay) in CHANNELS.items():
            with self.subTest(channel):
                ks = one(flux_kustomizations(render(FLUX / channel)), "Kustomization", tenant)
                spec = ks["spec"]
                self.assertEqual(spec["path"], overlay)
                self.assertIs(spec["prune"], True)
                self.assertIs(spec["wait"], False)
                self.assertEqual(spec["interval"], "10m0s")
                # The flux-system dependsOn (postgres-cluster, secrets, ...) can't be expressed
                # from a tenant, so a cold start retries every 2m instead of every 10m.
                self.assertEqual(spec["retryInterval"], "2m0s")
                self.assertNotIn("dependsOn", spec)

    def test_inside_the_tenant_guardrails(self) -> None:
        for channel, (tenant, _) in CHANNELS.items():
            for ks in flux_kustomizations(render(FLUX / channel)):
                with self.subTest(channel=channel, name=ks["metadata"]["name"]):
                    spec = ks["spec"]
                    # The entry's targetNamespace places it; naming one here is a second source of truth.
                    self.assertNotIn("namespace", ks["metadata"])
                    self.assertEqual(spec["serviceAccountName"], "flux-tenant")
                    self.assertEqual(spec["sourceRef"], {"kind": "GitRepository", "name": "flux-tenant"})
                    self.assertLessEqual(seconds(spec["timeout"]), MAX_TIMEOUT_S)
                    self.assertNotIn("kubeConfig", spec)
                    self.assertIn(spec.get("targetNamespace", tenant), (tenant,))
                    for dep in spec.get("dependsOn", []):
                        self.assertIn(dep.get("namespace", tenant), (tenant,))

    def test_no_private_value_in_the_flux_objects(self) -> None:
        # The platform's inline patch carried the owner email; this repo is public.
        for channel in CHANNELS:
            for path in (FLUX / channel).glob("*.yaml"):
                with self.subTest(path=str(path.relative_to(ROOT))):
                    self.assertNotRegex(path.read_text(), r"[\w.+-]+@[\w-]+\.[\w.]+")


class Overlays(unittest.TestCase):
    """The channel overlays, as both the platform (today) and the tenant (after the swap) apply them."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.rendered = {ch: render(K8S / Path(ov).name) for ch, (_, ov) in CHANNELS.items()}

    def test_no_namespace_object(self) -> None:
        # The stub creates and owns the Namespace (prune: disabled there too).
        for channel, objs in self.rendered.items():
            with self.subTest(channel):
                self.assertEqual([o for o in objs if o["kind"] == "Namespace"], [])

    def test_owner_email_comes_from_1password(self) -> None:
        for channel, objs in self.rendered.items():
            with self.subTest(channel):
                item = one(objs, "OnePasswordItem", "jarvis-live-owner")
                self.assertTrue(item["spec"]["itemPath"].startswith("vaults/HomeLab/items/"))
                dep = one(objs, "Deployment", "jarvis-live")
                (app,) = [c for c in dep["spec"]["template"]["spec"]["containers"] if c["name"] == "jarvis-live"]
                env = {e["name"]: e for e in app.get("env", [])}
                ref = env["JARVIS_LIVE_OWNER_EMAIL"]["valueFrom"]["secretKeyRef"]
                # Optional: the pod starts before the item exists, as with the OIDC client.
                self.assertEqual((ref["name"], ref["key"], ref["optional"]), ("jarvis-live-owner", "email", True))
                cm = one(objs, "ConfigMap", "jarvis-live-config")
                self.assertNotIn("JARVIS_LIVE_OWNER_EMAIL", cm["data"])

    def test_workloads_keep_their_egress_under_default_deny(self) -> None:
        # The stub denies all egress but DNS. Today nothing restricts these pods' egress, so the
        # allowance is all egress, for every pod except dispatch runs, whose fence is
        # NetworkPolicy/jarvis-dispatch (policy/dispatch.rego) and must stay the only one.
        for channel, objs in self.rendered.items():
            with self.subTest(channel):
                np = one(objs, "NetworkPolicy", "jarvis-live-egress")
                self.assertEqual(np["spec"]["policyTypes"], ["Egress"])
                self.assertEqual(np["spec"]["egress"], [{}])
                self.assertEqual(
                    np["spec"]["podSelector"],
                    {"matchExpressions": [{"key": "app", "operator": "NotIn", "values": [DISPATCH]}]},
                )

    def test_absorbed_objects_are_not_in_the_overlays(self) -> None:
        # Today's platform Kustomizations apply these overlays. If they also carried the
        # absorbed objects, two Kustomizations would own them until the swap, and the
        # platform deleting its own copy (prune) would delete the live object.
        for channel, objs in self.rendered.items():
            with self.subTest(channel):
                self.assertEqual([o for o in objs if o["kind"] == "PodMonitor"], [])
                names = {o["metadata"]["name"] for o in objs}
                self.assertNotIn("jarvis-live-mediamtx-lan", names)
                self.assertNotIn("jarvis-live-dashboard", names)


class Absorbed(unittest.TestCase):
    """Objects that lived in np-home-homelab, applied by the tenant entry only."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.entry = {ch: render(FLUX / ch) for ch in CHANNELS}

    def namespaced(self, channel: str) -> list[Obj]:
        return [o for o in self.entry[channel] if o["kind"] != "Kustomization"]

    def test_everything_lands_in_its_channel(self) -> None:
        for channel, (tenant, _) in CHANNELS.items():
            for o in self.namespaced(channel):
                with self.subTest(channel=channel, obj=o["metadata"]["name"]):
                    self.assertEqual(o["metadata"]["namespace"], tenant)

    def test_each_channel_scrapes_its_own_pods(self) -> None:
        for channel, (tenant, _) in CHANNELS.items():
            with self.subTest(channel):
                pm = one(self.namespaced(channel), "PodMonitor", "jarvis-live")
                # What the chart's Prometheus selects on (serviceMonitorSelectorNilUsesHelmValues).
                self.assertEqual(pm["metadata"]["labels"]["release"], "kube-prometheus-stack")
                self.assertNotIn("namespaceSelector", pm["spec"])  # own namespace only
                self.assertEqual(pm["spec"]["selector"]["matchLabels"], {"app": "jarvis-live"})
                (ep,) = pm["spec"]["podMetricsEndpoints"]
                self.assertEqual((ep["port"], ep["path"]), ("metrics", "/metrics"))
                # The dashboard's channel variable is label_values(..., namespace).
                for r in ep.get("relabelings", []):
                    self.assertNotEqual(r.get("targetLabel"), "namespace")

    def test_no_prometheus_rule_duplicates_the_gotify_alerts(self) -> None:
        for channel in CHANNELS:
            self.assertEqual([o for o in self.namespaced(channel) if o["kind"] == "PrometheusRule"], [])

    def test_one_dashboard_for_both_channels(self) -> None:
        # One ConfigMap, in live: its channel variable covers lab, and a second copy would
        # give Grafana two dashboards with one uid.
        self.assertEqual([o for o in self.namespaced("lab") if o["kind"] == "ConfigMap"], [])
        cm = one(self.namespaced("live"), "ConfigMap", "jarvis-live-dashboard")
        self.assertEqual(cm["metadata"]["labels"]["grafana_dashboard"], "1")
        (name,) = cm["data"]
        dash = json.loads(cm["data"][name])
        self.assertEqual(dash["uid"], "jarvis-live")
        self.assertEqual([v["name"] for v in dash["templating"]["list"]], ["namespace"])
        exprs = [t["expr"] for p in dash["panels"] for t in p.get("targets", []) if "jarvis_live_" in t["expr"]]
        self.assertGreater(len(exprs), 15)
        for e in exprs:
            self.assertIn('namespace="$namespace"', e)

    def test_lab_ingest_is_lab_only(self) -> None:
        self.assertEqual([o for o in self.namespaced("live") if o["kind"] == "Service"], [])

    def test_lab_ingest_service(self) -> None:
        svc = one(self.namespaced("lab"), "Service", "jarvis-live-mediamtx-lan")
        spec, ann = svc["spec"], svc["metadata"]["annotations"]
        self.assertEqual(spec["selector"], {"app": "jarvis-live-mediamtx"})
        # Only the publish ports: RTSP 8554 and the API 9997 never leave the cluster.
        ports = {(p["port"], p["protocol"], p["targetPort"]) for p in spec["ports"]}
        self.assertEqual(ports, {(1935, "TCP", "rtmp"), (8890, "UDP", "srt")})
        self.assertEqual(spec["type"], "LoadBalancer")
        # Not Local: MetalLB announces first-pool from only some nodes, and MediaMTX can run anywhere.
        self.assertEqual(spec["externalTrafficPolicy"], "Cluster")
        self.assertEqual(ann["metallb.universe.tf/loadBalancerIPs"], VIP)
        self.assertTrue(ann["external-dns.alpha.kubernetes.io/hostname"].endswith(".lab.apj.dev"))
        # Cloudflare carries neither RTMP nor SRT.
        self.assertEqual(ann["external-dns.alpha.kubernetes.io/cloudflare-proxied"], "false")


class Lint(unittest.TestCase):
    """np-home-homelab's scripts/flux_tenant_lint, when a checkout is at hand (CI always has one)."""

    def test_tenant_lint_is_clean(self) -> None:
        platform = os.environ.get("HOMELAB_GITOPS_DIR")
        if not platform:
            raise unittest.SkipTest("HOMELAB_GITOPS_DIR not set (deploy-ci runs the lint)")
        res = subprocess.run(
            ["python3", "-m", "scripts.flux_tenant_lint", "--cluster", "k3s2", "--root", str(ROOT),
             "--paths", "server/deploy/flux/k3s2", "--no-schema"],
            cwd=platform, capture_output=True, text=True,
        )  # fmt: skip
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


if __name__ == "__main__":
    unittest.main()
