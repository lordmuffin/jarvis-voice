"""Tests for scripts/release/forgejo_release.py (the Forgejo replacement for release-please).

Run: python3 -m unittest discover -s scripts/release   (make test-release)
Each test builds a throwaway git repo shaped like this one: the same config keys, version files
and markers, so the planner and the file updates run against real git history.
"""

import json
import subprocess
import tempfile
import textwrap
import unittest
from datetime import date
from pathlib import Path

import forgejo_release as fr

ROOT = Path(__file__).resolve().parents[2]
URL = "https://git.example/o/r"
TODAY = date(2026, 11, 29)

CONFIG = {
    "include-component-in-tag": True,
    "include-v-in-tag": False,
    "tag-separator": "-v",
    "packages": {
        "server": {
            "release-type": "python",
            "package-name": "server",
            "component": "server",
            "extra-files": [
                {"type": "generic", "path": "deploy/k8s/base/deployment.yaml"},
                {
                    "type": "toml",
                    "path": "uv.lock",
                    "jsonpath": "$.package[?(@.name.value=='jarvis-live')].version",
                },
            ],
        },
        "macos": {"release-type": "simple", "package-name": "macos", "component": "macos"},
        "web": {"release-type": "simple", "package-name": "web", "component": "web"},
    },
    "plugins": [
        {"type": "linked-versions", "groupName": "server and web", "components": ["server", "web"]}
    ],
}

FILES = {
    "release-please-config.json": json.dumps(CONFIG, indent=2) + "\n",
    ".release-please-manifest.json": json.dumps(
        {"server": "0.41.0", "macos": "0.17.0", "web": "0.41.0"}, indent=2
    )
    + "\n",
    "server/pyproject.toml": '[project]\nname = "jarvis-live"\nversion = "0.41.0"\n\n'
    '[tool.other]\nversion = "9.9.9"\n',
    "server/uv.lock": textwrap.dedent(
        """\
        [[package]]
        name = "anyio"
        version = "0.41.0"

        [[package]]
        name = "jarvis-live"
        version = "0.41.0"
        source = { editable = "." }
        """
    ),
    "server/deploy/k8s/base/deployment.yaml": "spec:\n"
    "  image: registry.example/jarvis-live:0.41.0 # x-release-please-version\n"
    "  sidecar: registry.example/other:0.41.0\n",
    "server/CHANGELOG.md": "# Changelog\n\n## [0.41.0](old) (2026-11-05)\n\n\n### Features\n\n"
    "* old feature\n",
    "web/CHANGELOG.md": "# Changelog\n\n## [0.41.0](old) (2026-11-05)\n",
    "web/index.html": "<html></html>\n",
    "macos/version.txt": "0.17.0\n",
    "macos/CHANGELOG.md": "# Changelog\n\n## [0.17.0](old) (2026-11-09)\n",
}


class GitRepo:
    def __init__(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "t@example.invalid")
        self.git("config", "user.name", "t")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "tag.gpgsign", "false")
        for rel, text in FILES.items():
            self.write(rel, text)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "chore: initial")
        for tag in ("server-v0.41.0", "web-v0.41.0", "macos-v0.17.0"):
            self.git("tag", tag)

    def close(self) -> None:
        self._tmp.cleanup()

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=self.root, check=True, capture_output=True, text=True
        ).stdout

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def commit(self, rel: str, message: str) -> str:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a") as f:
            f.write(message + "\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD").strip()

    def read(self, rel: str) -> str:
        return (self.root / rel).read_text()


class RepoCase(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = GitRepo()
        self.addCleanup(self.repo.close)

    def plan(self) -> dict[str, "fr.Release"]:
        return {r.component: r for r in fr.plan(self.repo.root, URL, TODAY)}


class ParseCommit(unittest.TestCase):
    def test_type_scope_subject(self) -> None:
        c = fr.parse_commit("abc", "feat(server): answer held asks\n\nbody")
        assert c is not None
        self.assertEqual((c.type, c.scope, c.subject, c.breaking), ("feat", "server", "answer held asks", False))

    def test_no_scope(self) -> None:
        c = fr.parse_commit("abc", "fix: a bug")
        assert c is not None
        self.assertEqual((c.type, c.scope), ("fix", None))

    def test_bang_is_breaking(self) -> None:
        c = fr.parse_commit("abc", "feat(server)!: drop v0 protocol")
        assert c is not None
        self.assertTrue(c.breaking)

    def test_footer_is_breaking(self) -> None:
        c = fr.parse_commit("abc", "feat: x\n\nBREAKING CHANGE: the y setting is gone")
        assert c is not None
        self.assertTrue(c.breaking)

    def test_not_conventional(self) -> None:
        self.assertIsNone(fr.parse_commit("abc", "Merge pull request 'x' (#1) from a into main"))
        self.assertIsNone(fr.parse_commit("abc", "update stuff"))


class Bump(unittest.TestCase):
    def test_levels(self) -> None:
        self.assertEqual(fr.bump("0.41.0", fr.PATCH), "0.41.1")
        self.assertEqual(fr.bump("0.41.3", fr.MINOR), "0.42.0")
        self.assertEqual(fr.bump("1.24.1", fr.MAJOR), "2.0.0")

    def test_breaking_before_1_0_is_major(self) -> None:
        # release-please's default (bump-minor-pre-major is not set in this repo).
        self.assertEqual(fr.bump("0.41.0", fr.MAJOR), "1.0.0")


class Plan(RepoCase):
    def test_nothing_to_release(self) -> None:
        self.repo.commit("server/x.py", "chore(server): tidy")
        self.repo.commit("server/y.py", "test(server): more tests")
        self.assertEqual(self.plan(), {})

    def test_feat_is_minor_and_links_web(self) -> None:
        self.repo.commit("server/x.py", "feat(server): new thing")
        p = self.plan()
        self.assertEqual(sorted(p), ["server", "web"])
        self.assertEqual((p["server"].old, p["server"].new), ("0.41.0", "0.42.0"))
        self.assertEqual(p["web"].new, "0.42.0")

    def test_web_fix_releases_server_too(self) -> None:
        self.repo.commit("web/app.ts", "fix(web): button")
        p = self.plan()
        self.assertEqual({c: r.new for c, r in p.items()}, {"server": "0.41.1", "web": "0.41.1"})
        self.assertEqual(p["server"].commits, [])
        self.assertEqual([c.subject for c in p["web"].commits], ["button"])

    def test_only_commits_under_the_package_path(self) -> None:
        self.repo.commit("macos/App.swift", "fix(macos): crash")
        self.repo.commit("docs/x.md", "feat: not in any package")
        p = self.plan()
        self.assertEqual({c: r.new for c, r in p.items()}, {"macos": "0.17.1"})

    def test_commits_before_the_tag_are_ignored(self) -> None:
        self.repo.commit("macos/App.swift", "feat(macos): old")
        self.repo.git("tag", "-f", "macos-v0.17.0")
        self.repo.commit("macos/App.swift", "fix(macos): new")
        self.assertEqual([c.subject for c in self.plan()["macos"].commits], ["new"])

    def test_docs_release_a_patch(self) -> None:
        self.repo.commit("macos/README.md", "docs(macos): how to build")
        self.assertEqual(self.plan()["macos"].new, "0.17.1")

    def test_release_commit_is_not_a_change(self) -> None:
        self.repo.commit("macos/version.txt", "chore: release main")
        self.assertEqual(self.plan(), {})

    def test_missing_base_tag_fails_loudly(self) -> None:
        self.repo.git("tag", "-d", "macos-v0.17.0")
        with self.assertRaisesRegex(fr.ReleaseError, "macos-v0.17.0"):
            self.plan()


class Apply(RepoCase):
    def test_writes_every_version_file(self) -> None:
        sha = self.repo.commit("server/x.py", "feat(server): new thing")
        fr.apply(self.repo.root, fr.plan(self.repo.root, URL, TODAY))

        manifest = json.loads(self.repo.read(".release-please-manifest.json"))
        self.assertEqual(manifest, {"server": "0.42.0", "macos": "0.17.0", "web": "0.42.0"})

        pyproject = self.repo.read("server/pyproject.toml")
        self.assertIn('[project]\nname = "jarvis-live"\nversion = "0.42.0"\n', pyproject)
        self.assertIn('[tool.other]\nversion = "9.9.9"', pyproject)

        lock = self.repo.read("server/uv.lock")
        self.assertIn('name = "jarvis-live"\nversion = "0.42.0"', lock)
        self.assertIn('name = "anyio"\nversion = "0.41.0"', lock)

        deploy = self.repo.read("server/deploy/k8s/base/deployment.yaml")
        self.assertIn("jarvis-live:0.42.0 # x-release-please-version", deploy)
        self.assertIn("other:0.41.0", deploy)

        self.assertEqual(self.repo.read("macos/version.txt"), "0.17.0\n")

        log = self.repo.read("server/CHANGELOG.md")
        entry = (
            f"# Changelog\n\n## [0.42.0]({URL}/compare/server-v0.41.0...server-v0.42.0) (2026-11-29)\n"
            f"\n\n### Features\n\n* **server:** new thing ([{sha[:7]}]({URL}/commit/{sha}))\n\n"
            "## [0.41.0](old)"
        )
        self.assertTrue(log.startswith(entry), log)

    def test_simple_package_bumps_version_txt(self) -> None:
        self.repo.commit("macos/App.swift", "fix(macos): crash")
        fr.apply(self.repo.root, fr.plan(self.repo.root, URL, TODAY))
        self.assertEqual(self.repo.read("macos/version.txt"), "0.17.1\n")

    def test_sections_in_order_breaking_first(self) -> None:
        self.repo.commit("macos/a", "docs(macos): d")
        self.repo.commit("macos/b", "fix(macos): f")
        self.repo.commit("macos/c", "feat(macos)!: big")
        notes = self.plan()["macos"].notes
        titles = [line for line in notes.splitlines() if line.startswith("### ")]
        self.assertEqual(titles, ["### ⚠ BREAKING CHANGES", "### Features", "### Bug Fixes", "### Documentation"])
        self.assertEqual(self.plan()["macos"].new, "1.0.0")

    def test_unscoped_item(self) -> None:
        self.repo.commit("macos/a", "fix: plain")
        self.assertIn("\n* plain ([", self.plan()["macos"].notes)


class Tagging(RepoCase):
    def test_untagged_manifest_versions(self) -> None:
        self.assertEqual(fr.untagged(self.repo.root), [])
        self.repo.commit("macos/App.swift", "fix(macos): crash")
        fr.apply(self.repo.root, fr.plan(self.repo.root, URL, TODAY))
        self.repo.git("commit", "-qam", "chore: release main")
        self.assertEqual([(c, t) for c, t, _ in fr.untagged(self.repo.root)], [("macos", "macos-v0.17.1")])
        self.repo.git("tag", "macos-v0.17.1")
        self.assertEqual(fr.untagged(self.repo.root), [])

    def test_release_body_is_that_versions_section(self) -> None:
        self.repo.commit("macos/App.swift", "fix(macos): crash")
        fr.apply(self.repo.root, fr.plan(self.repo.root, URL, TODAY))
        (_, _, body), = fr.untagged(self.repo.root)
        self.assertIn("### Bug Fixes", body)
        self.assertIn("crash", body)
        self.assertNotIn("0.17.0", body)


class RealConfig(unittest.TestCase):
    """This repo's own release-please-config.json: every path the release PR writes exists."""

    def test_packages_and_extra_files_exist(self) -> None:
        pkgs = fr.load_packages(ROOT)
        manifest = json.loads((ROOT / fr.MANIFEST).read_text())
        self.assertEqual(sorted(p.path for p in pkgs), sorted(manifest))
        for p in pkgs:
            self.assertTrue((ROOT / p.path / "CHANGELOG.md").is_file(), p.path)
            for extra in p.extra_files:
                self.assertTrue((ROOT / p.path / extra["path"]).is_file(), extra)
            if p.release_type == "python":
                self.assertTrue((ROOT / p.path / "pyproject.toml").is_file(), p.path)

    def test_marker_line_is_found(self) -> None:
        text = (ROOT / "server/deploy/k8s/base/deployment.yaml").read_text()
        manifest = json.loads((ROOT / fr.MANIFEST).read_text())
        self.assertEqual(fr.set_marker_versions(text, manifest["server"]), text)
        self.assertNotEqual(fr.set_marker_versions(text, "99.0.0"), text)

    def test_workflow_sets_up_python_before_the_script(self) -> None:
        # The script needs Python 3.11+ (datetime.UTC); the runner image's python3 may be older.
        text = (ROOT / ".github/workflows/release-please.yml").read_text()
        setup = text.find("uses: actions/setup-python@")
        self.assertNotEqual(setup, -1, "Release PR workflow does not set up Python")
        self.assertLess(setup, text.find("forgejo_release.py tag"))
        self.assertIn('python-version: "3.12"', text)


if __name__ == "__main__":
    unittest.main()
