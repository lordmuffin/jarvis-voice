"""Tests for scripts/deploy-channel.sh (moving deploy/lab and deploy/live) and for the image
name being the same everywhere it is written down.

Run: python3 -m unittest discover -s scripts/release   (make test-release)
Each test builds a throwaway repo with a bare `origin`, shaped like this one: main, the lab
overlay with its `images:` entry and the base Deployment's release-pinned image line.
"""

import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/deploy-channel.sh"
IMAGE = "git.apj.dev/lordmuffin/jarvis-live"
RUNNER = "git.apj.dev/lordmuffin/jarvis-dispatch-runner"

OVERLAY = f"""\
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
  - ../base
images:
  - name: {IMAGE}
    newTag: sha-0000000
patches:
  - target: {{kind: ConfigMap, name: x}}
    patch: |
      - op: add
        newTag: not-this-one
"""


def deployment(version: str) -> str:
    return f"spec:\n  image: {IMAGE}:{version} # x-release-please-version\n"


class Channels(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.origin = base / "origin.git"
        self.root = base / "work"
        subprocess.run(["git", "init", "-q", "--bare", str(self.origin)], check=True)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.root)], check=True)
        for k, v in {
            "user.email": "t@example.invalid",
            "user.name": "t",
            "commit.gpgsign": "false",
            "tag.gpgsign": "false",
        }.items():
            self.git("config", k, v)
        self.git("remote", "add", "origin", str(self.origin))
        self.write("server/deploy/k8s/jarvis-live-lab/kustomization.yaml", OVERLAY)
        self.write("server/deploy/k8s/base/deployment.yaml", deployment("0.41.0"))
        self.first = self.commit("chore: initial")
        self.second = self.commit("feat(server): two", "server/x.py", "two\n")
        self.git("push", "-q", "origin", "main")

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=self.root, check=True, capture_output=True, text=True
        ).stdout.strip()

    def write(self, rel: str, text: str) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def commit(self, message: str, rel: str | None = None, text: str = "") -> str:
        if rel:
            self.write(rel, text)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")

    def run_script(self, *args: str) -> subprocess.CompletedProcess[str]:
        self.git("fetch", "-q", "--force", "--tags", "origin", "+refs/heads/*:refs/remotes/origin/*")
        return subprocess.run(
            ["sh", str(SCRIPT), *args], cwd=self.root, capture_output=True, text=True
        )

    def origin_rev(self, ref: str) -> str:
        return subprocess.run(
            ["git", "--git-dir", str(self.origin), "rev-parse", ref],
            check=True, capture_output=True, text=True,
        ).stdout.strip()

    def origin_show(self, ref: str, path: str) -> str:
        return subprocess.run(
            ["git", "--git-dir", str(self.origin), "show", f"{ref}:{path}"],
            check=True, capture_output=True, text=True,
        ).stdout

    # ---- pin ---------------------------------------------------------------------------

    def test_pin_sets_only_the_lab_image_tag(self) -> None:
        f = self.root / "server/deploy/k8s/jarvis-live-lab/kustomization.yaml"
        r = self.run_script("pin", str(f), "sha-abcdef0")
        self.assertEqual(r.returncode, 0, r.stderr)
        text = f.read_text()
        self.assertIn(f"  - name: {IMAGE}\n    newTag: sha-abcdef0\n", text)
        self.assertIn("newTag: not-this-one", text)

    def test_pin_rejects_a_non_sha_tag(self) -> None:
        f = self.root / "server/deploy/k8s/jarvis-live-lab/kustomization.yaml"
        self.assertNotEqual(self.run_script("pin", str(f), "latest").returncode, 0)

    # ---- lab ---------------------------------------------------------------------------

    def test_lab_is_the_commit_plus_one_pin(self) -> None:
        r = self.run_script("lab", self.second)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("moved=true", r.stdout)
        self.assertEqual(self.origin_rev("deploy/lab^1"), self.second)
        overlay = self.origin_show("deploy/lab", "server/deploy/k8s/jarvis-live-lab/kustomization.yaml")
        self.assertIn(f"newTag: sha-{self.second[:7]}", overlay)

    def test_lab_push_never_goes_backwards(self) -> None:
        self.run_script("lab", self.second)
        r = self.run_script("lab", self.first, "push")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("moved=false", r.stdout)
        self.assertEqual(self.origin_rev("deploy/lab^1"), self.second)

    def test_lab_dispatch_may_go_backwards(self) -> None:
        self.run_script("lab", self.second)
        r = self.run_script("lab", self.first, "dispatch")
        self.assertIn("moved=true", r.stdout, r.stderr)
        self.assertEqual(self.origin_rev("deploy/lab^1"), self.first)

    def test_lab_only_runs_main(self) -> None:
        self.git("checkout", "-q", "-b", "side")
        side = self.commit("feat: side", "server/y.py", "y\n")
        r = self.run_script("lab", side)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("not on main", r.stderr)

    # ---- live --------------------------------------------------------------------------

    def release(self, version: str) -> str:
        self.git("checkout", "-q", "main")
        self.write("server/deploy/k8s/base/deployment.yaml", deployment(version))
        sha = self.commit("chore: release main")
        self.git("tag", f"server-v{version}")
        self.git("push", "-q", "origin", "main", f"server-v{version}")
        return sha

    def test_live_waits_for_lab(self) -> None:
        self.run_script("lab", self.second)  # lab is on the commit before the release
        self.release("0.42.0")
        r = self.run_script("live", "server-v0.42.0")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("lab has not run", r.stderr)

    def test_live_moves_to_the_tagged_commit(self) -> None:
        sha = self.release("0.42.0")
        self.run_script("lab", sha)
        r = self.run_script("live", "server-v0.42.0")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("moved=true", r.stdout)
        self.assertEqual(self.origin_rev("deploy/live"), sha)

    def test_live_refuses_a_tag_whose_manifest_pins_another_image(self) -> None:
        self.git("tag", "server-v9.9.9", self.second)  # its deployment still pins 0.41.0
        self.git("push", "-q", "origin", "server-v9.9.9")
        self.run_script("lab", self.second)
        r = self.run_script("live", "server-v9.9.9")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn(f"{IMAGE}:9.9.9", r.stderr)

    def test_live_rollback_by_dispatch(self) -> None:
        old = self.release("0.42.0")
        self.run_script("lab", old)
        self.run_script("live", "server-v0.42.0")
        new = self.release("0.43.0")
        self.run_script("lab", new)
        self.run_script("live", "server-v0.43.0")
        self.assertIn("moved=false", self.run_script("live", "server-v0.42.0", "push").stdout)
        r = self.run_script("live", "server-v0.42.0", "dispatch")
        self.assertIn("moved=true", r.stdout, r.stderr)
        self.assertEqual(self.origin_rev("deploy/live"), old)


class ImageName(unittest.TestCase):
    """The image names in the workflow, the manifests and the server agree."""

    def read(self, rel: str) -> str:
        return (ROOT / rel).read_text()

    def test_workflow_builds_what_the_manifests_run(self) -> None:
        wf = self.read(".github/workflows/server-image.yml")
        self.assertIn(f"IMAGE: {IMAGE}\n", wf)
        self.assertIn(f"RUNNER_IMAGE: {RUNNER}\n", wf)
        self.assertRegex(
            self.read("server/deploy/k8s/base/deployment.yaml"),
            rf"image: {re.escape(IMAGE)}:\d+\.\d+\.\d+ # x-release-please-version",
        )
        self.assertIn(f"image: {IMAGE}:0.0.0", self.read("server/deploy/k8s/base/cronjob-backup.yaml"))
        self.assertIn(f"  - name: {IMAGE}\n", self.read("server/deploy/k8s/jarvis-live-lab/kustomization.yaml"))
        self.assertIn(f'"{RUNNER}:sha-', self.read("server/src/jarvis_live/config.py"))
        self.assertIn(f'want="image: {IMAGE}:', self.read(".github/workflows/deploy-ci.yml"))

    def test_no_ghcr_left_in_the_deploy_path(self) -> None:
        for rel in (
            ".github/workflows/server-image.yml",
            "server/deploy/k8s/base/deployment.yaml",
            "server/deploy/k8s/base/cronjob-backup.yaml",
            "server/deploy/k8s/jarvis-live-lab/kustomization.yaml",
            "server/src/jarvis_live/config.py",
        ):
            self.assertNotIn("ghcr.io/lordmuffin", self.read(rel), rel)


class PullSecret(unittest.TestCase):
    """git.apj.dev needs sign-in to pull (homelab-gitops docs/forgejo-repo-migration.md D1), so
    every pod that runs our images names the pull Secret, and CI's job containers log in."""

    SECRET = "jarvis-live-registry-pull"

    def read(self, rel: str) -> str:
        return (ROOT / rel).read_text()

    def test_the_secret_comes_from_1password_as_dockerconfigjson(self) -> None:
        item = self.read("server/deploy/k8s/base/registry-pull.yaml")
        self.assertIn("kind: OnePasswordItem", item)
        self.assertIn(f"  name: {self.SECRET}\n", item)
        self.assertIn(f'itemPath: "vaults/HomeLab/items/{self.SECRET}"', item)
        self.assertIn("type: kubernetes.io/dockerconfigjson", item)
        self.assertIn("  - registry-pull.yaml\n", self.read("server/deploy/k8s/base/kustomization.yaml"))

    def test_pods_running_our_image_name_it(self) -> None:
        for rel in ("server/deploy/k8s/base/deployment.yaml", "server/deploy/k8s/base/cronjob-backup.yaml"):
            self.assertRegex(
                self.read(rel), rf"imagePullSecrets:\n\s+- name: {self.SECRET}\n", rel
            )
        self.assertIn(f'dispatch_image_pull_secret: str = "{self.SECRET}"', self.read("server/src/jarvis_live/config.py"))

    def test_smoke_jobs_log_in_to_pull(self) -> None:
        wf = self.read(".github/workflows/server-image.yml")
        creds = "      credentials:\n        username: lordmuffin\n        password: ${{ secrets.REGISTRY_TOKEN }}\n"
        self.assertEqual(wf.count(creds), 2, "smoke and smoke-runner")


if __name__ == "__main__":
    unittest.main()
