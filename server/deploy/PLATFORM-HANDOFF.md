# Platform handoff: jarvis-live becomes a Flux tenant

For np-home-homelab's Stage 8 (S5 in its `docs/plans/flux-app-repo-ownership.md`): what this
repo took over, what stays on the platform, and what the swap must do. Delete this file once
the swap is done and verified.

Paths on the left are in np-home-homelab at `8157a8e6` (origin/main, 2026-11-28).

## What moved here

| np-home-homelab file | Here | Notes |
|---|---|---|
| `clusters/k3s2/ai/jarvis-live.yaml`, Kustomization `ai-jarvis-live` | `flux/k3s2/live/jarvis-live.yaml` | Same path, interval, prune and `wait: false`. Timeout 10m → 5m (tenant ceiling). `retryInterval: 2m0s` added, because the dependsOn is gone (below). |
| `clusters/k3s2/ai/jarvis-live.yaml`, GitRepository `jarvis-voice` | none | Replaced by the stub's `GitRepository/flux-tenant` (branch `deploy/live`). |
| `clusters/k3s2/ai/jarvis-live-lab.yaml`, Kustomization `ai-jarvis-live-lab` | `flux/k3s2/lab/jarvis-live-lab.yaml` | Same as live. |
| `clusters/k3s2/ai/jarvis-live-lab.yaml`, GitRepository `jarvis-voice-lab` | none | The stub's `GitRepository/flux-tenant` (branch `deploy/lab`). |
| the inline owner-email `patches` in both files above | `k8s/base/owner-email.yaml` + an optional `secretKeyRef` in `k8s/base/deployment.yaml` | This repo is public (GitHub mirror), so the value is not committed here. It comes from the 1Password item **`jarvis-live-owner`**, field **`email`**, which does not exist yet. |
| `clusters/k3s2/ai/jarvis-live-lab-ingest.yaml`, `apps/ai/jarvis-live-lab-ingest/kustomization.yaml`, `apps/ai/jarvis-live-lab-ingest/service.yaml` | `k8s/tenant/lab/service-mediamtx-lan.yaml` | Same Service (`jarvis-live-mediamtx-lan`, VIP `192.168.10.28`), so the tenant adopts the live object. No Flux Kustomization of its own: the lab entry applies it. |
| `clusters/k3s2/observability/jarvis-live.yaml`, `apps/observability/jarvis-live/kustomization.yaml`, `apps/observability/jarvis-live/podmonitor.yaml` | `k8s/tenant/podmonitor/podmonitor.yaml`, once per channel namespace | Was one PodMonitor in `observability` with `namespaceSelector` on both channels. A tenant writes only its own namespace, so each channel ships its own, with the same label, selector and endpoint. |
| `apps/observability/jarvis-live/dashboard-jarvis-live.json` | `k8s/tenant/live/dashboard-jarvis-live.json` (ConfigMap `jarvis-live-dashboard` in `jarvis-live`) | From this repo's own copy (it was `server/deploy/grafana/jarvis-live.json`), which is newer than np-home-homelab's: it has the LLM engine row. |
| `tests/tdd/test_jarvis_live_observability.py` | `scripts/tdd/test_flux_tenant.py` (`Absorbed`) | Every check on the PodMonitor and the dashboard. The Flux-wiring checks are replaced by `Entries`. |
| `tests/tdd/test_jarvis_live_stream_ingest.py` | `scripts/tdd/test_flux_tenant.py` (`Absorbed.test_lab_ingest_*`) | The Service's own checks. The pool and uniqueness checks need np-home-homelab's MetalLB files and stay there (see the swap list). |

The absorbed objects are applied **only by the tenant entries**, not through the channel
overlays. Today's `ai-jarvis-live{,-lab}` apply the overlays, so putting them there would
give each object two Flux owners until the swap, and deleting the platform's copy (with
prune) would delete the live object. After the swap, fold `k8s/tenant/<channel>` into the
channel overlays.

Also changed in the overlays, ahead of the swap:

- **No Namespace object.** The stub owns it. Both Namespaces already carry
  `kustomize.toolkit.fluxcd.io/prune: disabled`, so `ai-jarvis-live{,-lab}` drop them from
  their inventory and leave them in place. Until the stubs exist, a cluster rebuilt from
  scratch would not get these namespaces: land the swap soon after this.
- **`NetworkPolicy/jarvis-live-egress`** (`k8s/base/egress.yaml`): all egress for every pod
  except dispatch runs (`app NotIn [jarvis-dispatch]`). The stub adds default-deny egress;
  this keeps today's behaviour (nothing restricts these pods' egress now). It changes
  nothing before the swap. Narrowing it to named peers is a follow-up.

## What stays on the platform

Nothing here replaces these, and the tenant cannot create them:

- **Databases:** `apps/storage/postgres-cluster/database-jarvis-live.yaml`,
  `database-jarvis-live-lab.yaml` (roles and CNPG `Database`s), the CNPG cluster itself, and
  `tests/tdd/test_jarvis_live_pgvector.py`.
- **DB ExternalSecrets:** `apps/secrets/external-secret-jarvis-live-db.yaml`,
  `external-secret-jarvis-live-lab-db.yaml`, and the reflection of `jarvis-live{,-lab}-db-app`
  into the tenant namespaces.
- TLS reflection lists (`apps/networking/certmanager/resources/apj-dev.yaml`,
  `lab-apj-dev.yaml`), the Pocket ID client (`scripts/pocket-id-client/apps.d/jarvis-live.json`),
  the Velero exclusion of `jarvis-live-lab`, the LiteLLM proxy keys, `family-apps`, the
  home-status probes and the user-onboarding spec.
- `tests/tdd/test_jarvis_workloads.py` is about `apps/ai/jarvis`, not jarvis-live: nothing
  there moved.

## What the swap must do

1. **Stubs**, from the contract's shape, in `clusters/k3s2/tenants/`:

   | Stub | `tenant` | `branch` | `flux_path` |
   |---|---|---|---|
   | `jarvis-live.yaml` | `jarvis-live` | `deploy/live` | `./server/deploy/flux/k3s2/live` |
   | `jarvis-live-lab.yaml` | `jarvis-live-lab` | `deploy/lab` | `./server/deploy/flux/k3s2/lab` |

   `repo: lordmuffin/jarvis-voice` for both. The 1Password items
   `flux-tenant-jarvis-live{,-lab}-deploy-key` and `-commit-status`, and two read-only deploy
   keys on the repo, must exist first.
2. **Orphan, then delete**, these platform Kustomizations: `ai-jarvis-live`,
   `ai-jarvis-live-lab`, `ai-jarvis-live-lab-ingest`, `observability-jarvis-live`. Remove
   them from `tests/tdd/flux_health_gate_allowlist.yaml` (`ungated_dependencies` and
   `leaves`), and add `tenant-jarvis-live` and `tenant-jarvis-live-lab` to `leaves`. Delete
   `apps/ai/jarvis-live-lab-ingest/`, `apps/observability/jarvis-live/` and the two test files
   above, and fix the other readers of the old names (`tests/tdd/test_family_apps.py`,
   `scripts/flux_drift`, `scripts/flux_build_diff`, docs).
3. **The owner email.** Create the 1Password item `jarvis-live-owner` (field `email`) before
   the swap, or accept that there is none. It only matters for the first sign-in claiming
   the owner account, which on both channels has happened; `jarvis-live claim-owner` does
   the same by hand.
4. **Pod Security labels.** Today's overlays set `pod-security.kubernetes.io/enforce: baseline`
   and `warn: restricted` on both Namespaces. The stub's Namespace doesn't. When the stub
   applies the Namespace with the same field manager (kustomize-controller), server-side
   apply drops labels it no longer sets. Either add the two labels to
   `apps/platform/flux-tenant/namespace.yaml` (for every tenant, or through a variable), or
   accept losing them.
5. **The dashboard.** Grafana's sidecar searches only `observability`
   (`apps/observability/grafana/release.yaml`, `sidecar.dashboards`). Add `jarvis-live` to
   its `searchNamespace` (a comma-separated list is allowed; the chart then grants the
   sidecar read on ConfigMaps there) in the same PR that deletes
   `apps/observability/jarvis-live/`, or the dashboard disappears.
6. **The VIP.** `test_jarvis_live_stream_ingest.py` checked that `192.168.10.28` is in
   `first-pool` and held by nothing else, by scanning `apps/`. That scan no longer sees it.
   Keep a reserved entry for `.28` (jarvis-live-lab tenant) in the MetalLB address comment
   and in whatever replaces that test.
7. **dependsOn.** `ai-jarvis-live{,-lab}` depended on `cluster-config` (node label the
   Deployment's affinity needs), `1password`, `postgres-cluster` and `secrets`. A tenant
   can't name flux-system objects; the stub depends on `1password` only. The others only
   order a cold start, and the app Kustomizations retry every 2m. If that's not enough, add
   them to these two stubs' `dependsOn` (a deliberate deviation from the stub shape).
8. **Verify** (from `docs/flux-tenants.md` §Moving an app): `flux get kustomizations -n
   jarvis-live` and `-n jarvis-live-lab`; the Deployment, Service, PVCs and
   `jarvis-live-mediamtx-lan` carry `kustomize.toolkit.fluxcd.io/name: jarvis-live` (or
   `-lab`, or `flux-tenant` for the absorbed ones); pod UIDs and PVC volume names unchanged;
   the app still reaches Postgres, Whisper and LiteLLM under the default-deny egress;
   `jarvis-ingest.lab.apj.dev` still answers on 1935; the dashboard loads in Grafana.

## family-apps

`services-family-apps` (`clusters/k3s2/services/family-apps.yaml`) copies ConfigMap
`family-apps` into `jarvis-live` and `jarvis-live-lab`
(`apps/services/family-apps/jarvis-live{,-lab}/`), and `dependsOn` `ai-jarvis-live` and
`ai-jarvis-live-lab` only so that the namespaces exist first. Those Kustomizations go away
with the swap. Options:

- **A. Depend on the stubs** (`tenant-jarvis-live`, `tenant-jarvis-live-lab`). The stub
  creates the Namespace, so this keeps exactly today's ordering, all inside flux-system. The
  cost: the stubs stop being leaves, so they move from `leaves` to a dependsOn-target entry
  in the health-gate allowlist. They still need no `wait`: Ready after apply is all
  family-apps needs.
- **B. Drop the two edges.** On a cold start the ConfigMap apply fails until the namespaces
  exist, and Flux retries. Simplest, but family-apps is red for a while on every rebuild,
  and a real failure there is harder to tell apart.
- **C. Reflect it.** Keep one `family-apps` ConfigMap in a platform namespace and let
  reflector copy it into the tenant namespaces (as with the TLS secrets). No dependsOn at
  all, but it changes how every family-apps consumer gets the list, not only jarvis-live.
- **D. Ship it from this repo.** Rejected: the list is shared by every family app and has
  one owner, the platform.

Recommendation: **A**. It is the smallest change that keeps today's behaviour, and the
stub really is what the edge is about (the namespace).
