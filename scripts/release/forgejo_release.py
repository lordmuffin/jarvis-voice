#!/usr/bin/env python3
"""Release PRs and release tags on Forgejo, in place of release-please (GitHub API only).

It keeps release-please's model and files, so nothing downstream changes:

* ``release-please-config.json`` names the packages (path, component, release type, extra
  files) and the ``linked-versions`` group (server and web release together, at one version).
* ``.release-please-manifest.json`` holds each package's released version.
* Versions come from Conventional Commits since the package's last tag
  (``<component>-v<version>``), counting only commits that touch the package's path:
  a breaking change bumps major, ``feat`` minor, ``fix``/``perf``/``revert``/``docs``/``deps``
  patch. Other types (chore, ci, test, refactor, style, build) release nothing.

Two commands, run by .github/workflows/release-please.yml on every push to main:

``tag``         every manifest version without its tag yet (the release PR was just merged)
                gets the tag on HEAD, pushed, and a Forgejo release whose notes are that
                version's CHANGELOG section. Pushed with a personal token so the tag
                workflows (server-image, release, macos-release) fire.
``release-pr``  works out the next release, writes it (manifest, CHANGELOGs, version files) as
                one ``chore: release main`` commit on the ``release/main`` branch, force-pushes
                it and opens or updates the release PR. Merging that PR is the release.

``plan`` prints what ``release-pr`` would release, and changes nothing.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from pathlib import Path

CONFIG = "release-please-config.json"
MANIFEST = ".release-please-manifest.json"
BRANCH = "release/main"
TITLE = "chore: release main"
MARKER = "x-release-please-version"

PATCH, MINOR, MAJOR = 1, 2, 3
SECTIONS = [  # release-please's default changelog sections that are not hidden
    ("feat", "Features", MINOR),
    ("fix", "Bug Fixes", PATCH),
    ("perf", "Performance Improvements", PATCH),
    ("revert", "Reverts", PATCH),
    ("docs", "Documentation", PATCH),
    ("deps", "Dependencies", PATCH),
]
LEVEL = {t: lvl for t, _, lvl in SECTIONS}
HEADER = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[^)]+)\))?(?P<bang>!)?: (?P<subject>.+)$")
SEMVER = re.compile(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?")


class ReleaseError(Exception):
    pass


@dataclass
class Commit:
    sha: str
    type: str
    scope: str | None
    subject: str
    breaking: bool


@dataclass
class Package:
    path: str
    component: str
    release_type: str
    extra_files: list[dict] = field(default_factory=list)


@dataclass
class Release:
    package: Package
    old: str
    new: str
    commits: list[Commit]
    notes: str  # the CHANGELOG entry, heading included

    @property
    def component(self) -> str:
        return self.package.component

    @property
    def tag(self) -> str:
        return tag_name(self.component, self.new)


def tag_name(component: str, version: str) -> str:
    return f"{component}-v{version}"


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True, text=True
    ).stdout


def parse_commit(sha: str, message: str) -> Commit | None:
    first, _, body = message.strip().partition("\n")
    m = HEADER.match(first.strip())
    if not m:
        return None
    breaking = bool(m["bang"]) or bool(re.search(r"^BREAKING[ -]CHANGE:", body, re.M))
    return Commit(sha, m["type"], m["scope"], m["subject"].strip(), breaking)


def level(c: Commit) -> int:
    return MAJOR if c.breaking else LEVEL.get(c.type, 0)


def bump(version: str, lvl: int) -> str:
    major, minor, patch = (int(x) for x in version.split("-")[0].split("."))
    if lvl == MAJOR:
        return f"{major + 1}.0.0"
    if lvl == MINOR:
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def _key(version: str) -> tuple[int, ...]:
    return tuple(int(x) for x in version.split("-")[0].split("."))


def load_packages(root: Path) -> list[Package]:
    cfg = json.loads((root / CONFIG).read_text())
    if cfg.get("tag-separator", "-v") != "-v" or cfg.get("include-v-in-tag", False):
        raise ReleaseError(f"{CONFIG}: only <component>-v<version> tags are supported")
    return [
        Package(path, p.get("component", path), p.get("release-type", "simple"), p.get("extra-files", []))
        for path, p in cfg["packages"].items()
    ]


def linked_groups(root: Path) -> list[list[str]]:
    cfg = json.loads((root / CONFIG).read_text())
    return [p["components"] for p in cfg.get("plugins", []) if p.get("type") == "linked-versions"]


def commits_since(root: Path, tag: str, path: str) -> list[Commit]:
    if not git(root, "tag", "--list", tag).strip():
        raise ReleaseError(f"tag {tag} (the manifest's version) does not exist; fetch tags first")
    out = git(root, "log", "--format=%H%x1f%B%x1e", f"{tag}..HEAD", "--", path)
    commits = []
    for rec in out.split("\x1e"):
        if not rec.strip():
            continue
        sha, _, message = rec.strip().partition("\x1f")
        c = parse_commit(sha, message)
        if c is not None and level(c):
            commits.append(c)
    return commits


def notes_for(component: str, old: str, new: str, commits: list[Commit], url: str, today: date) -> str:
    head = f"## [{new}]({url}/compare/{tag_name(component, old)}...{tag_name(component, new)}) ({today:%Y-%m-%d})\n\n"

    def item(c: Commit) -> str:
        scope = f"**{c.scope}:** " if c.scope else ""
        return f"* {scope}{c.subject} ([{c.sha[:7]}]({url}/commit/{c.sha}))"

    groups = [("⚠ BREAKING CHANGES", [c for c in commits if c.breaking])]
    groups += [(title, [c for c in commits if c.type == t]) for t, title, _ in SECTIONS]
    body = "\n".join(f"\n### {title}\n\n" + "\n".join(map(item, cs)) + "\n" for title, cs in groups if cs)
    return head + body + "\n"


def plan(root: Path, url: str, today: date) -> list[Release]:
    manifest = json.loads((root / MANIFEST).read_text())
    pkgs = load_packages(root)
    found = {}
    for p in pkgs:
        old = manifest[p.path]
        commits = commits_since(root, tag_name(p.component, old), p.path)
        found[p.component] = (p, old, commits, max((level(c) for c in commits), default=0))

    new = {c: bump(old, lvl) for c, (_, old, _, lvl) in found.items() if lvl}
    for group in linked_groups(root):
        members = [c for c in group if c in found]
        lvl = max(found[c][3] for c in members)
        if lvl:
            top = max((found[c][1] for c in members), key=_key)
            for c in members:
                new[c] = bump(top, lvl)

    return [
        Release(p, old, new[c], commits, notes_for(c, old, new[c], commits, url, today))
        for c, (p, old, commits, _) in found.items()
        if c in new
    ]


def set_marker_versions(text: str, version: str) -> str:
    return "".join(
        SEMVER.sub(version, line, count=1) if MARKER in line else line
        for line in text.splitlines(keepends=True)
    )


def _set_pyproject(text: str, version: str) -> str:
    m = re.search(r"^\[project\]\n(?:(?!\[).*\n)*?version = \"[^\"]*\"", text, re.M)
    if not m:
        raise ReleaseError("pyproject.toml: no version under [project]")
    head = text[: m.end()]
    head = re.sub(r'version = "[^"]*"$', f'version = "{version}"', head)
    return head + text[m.end() :]


def _set_uv_lock(text: str, name: str, version: str) -> str:
    out, n = re.subn(
        rf'(\[\[package\]\]\nname = "{re.escape(name)}"\nversion = ")[^"]*(")', rf"\g<1>{version}\g<2>", text
    )
    if n != 1:
        raise ReleaseError(f"uv.lock: expected one package {name!r}, found {n}")
    return out


def _edit(path: Path, fn) -> None:  # type: ignore[no-untyped-def]
    path.write_text(fn(path.read_text()))


def apply(root: Path, releases: list[Release]) -> None:
    manifest = json.loads((root / MANIFEST).read_text())
    for r in releases:
        base = root / r.package.path
        manifest[r.package.path] = r.new
        if r.package.release_type == "python":
            _edit(base / "pyproject.toml", lambda t, v=r.new: _set_pyproject(t, v))
        elif (base / "version.txt").exists():
            (base / "version.txt").write_text(r.new + "\n")
        for extra in r.package.extra_files:
            target = base / extra["path"]
            if extra["type"] == "generic":
                _edit(target, lambda t, v=r.new: set_marker_versions(t, v))
            elif extra["type"] == "toml" and target.name == "uv.lock":
                name = re.search(r"name\.value=='([^']+)'", extra["jsonpath"])
                if not name:
                    raise ReleaseError(f"unsupported jsonpath {extra['jsonpath']!r}")
                _edit(target, lambda t, n=name[1], v=r.new: _set_uv_lock(t, n, v))
            else:
                raise ReleaseError(f"unsupported extra file {extra}")
        log = base / "CHANGELOG.md"
        text = log.read_text() if log.exists() else "# Changelog\n\n"
        title = "# Changelog\n\n"
        rest = text[len(title) :] if text.startswith(title) else text
        log.write_text(title + r.notes + rest)
    (root / MANIFEST).write_text(json.dumps(manifest, indent=2) + "\n")


def changelog_section(text: str, version: str) -> str:
    m = re.search(rf"^## \[{re.escape(version)}\].*\n((?:(?!## ).*\n?)*)", text, re.M)
    return m[1].strip() + "\n" if m else ""


def untagged(root: Path) -> list[tuple[str, str, str]]:
    """(component, tag, release notes) for each manifest version that has no tag yet."""
    manifest = json.loads((root / MANIFEST).read_text())
    out = []
    for p in load_packages(root):
        tag = tag_name(p.component, manifest[p.path])
        if not git(root, "tag", "--list", tag).strip():
            log = root / p.path / "CHANGELOG.md"
            notes = changelog_section(log.read_text(), manifest[p.path]) if log.exists() else ""
            out.append((p.component, tag, notes))
    return out


# ---- Forgejo -------------------------------------------------------------------------------


class Forgejo:
    def __init__(self, api: str, repo: str, token: str) -> None:
        self.base = f"{api.rstrip('/')}/repos/{repo}"
        self.token = token

    def call(self, method: str, path: str, body: dict | None = None):  # type: ignore[no-untyped-def]
        req = urllib.request.Request(
            self.base + path,
            method=method,
            data=json.dumps(body).encode() if body is not None else None,
            headers={"Authorization": f"token {self.token}", "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read()
        except urllib.error.HTTPError as e:
            raise ReleaseError(f"{method} {path}: HTTP {e.code} {e.read().decode(errors='replace')[:300]}") from e
        return json.loads(raw) if raw else None


def _env(name: str) -> str:
    value = os.environ.get(name, "")
    if not value:
        raise ReleaseError(f"{name} is not set")
    return value


def _forgejo() -> Forgejo:
    api = os.environ.get("GITHUB_API_URL") or _env("GITHUB_SERVER_URL").rstrip("/") + "/api/v1"
    return Forgejo(api, _env("GITHUB_REPOSITORY"), _env("RELEASE_TOKEN"))


def _url() -> str:
    server = os.environ.get("GITHUB_SERVER_URL", "https://git.apj.dev")
    return f"{server.rstrip('/')}/{os.environ.get('GITHUB_REPOSITORY', 'lordmuffin/jarvis-voice')}"


def cmd_tag(root: Path) -> None:
    todo = untagged(root)
    if not todo:
        print("every manifest version is tagged")
        return
    sha = git(root, "rev-parse", "HEAD").strip()
    for _, tag, _ in todo:
        git(root, "tag", tag, sha)
    git(root, "push", "origin", *(f"refs/tags/{t}" for _, t, _ in todo))
    api = _forgejo()
    for _, tag, notes in todo:
        api.call("POST", "/releases", {"tag_name": tag, "name": tag, "body": notes, "target_commitish": sha})
        print(f"released {tag} at {sha[:7]}")


def cmd_release_pr(root: Path) -> None:
    releases = plan(root, _url(), datetime.now(UTC).date())
    if not releases:
        print("nothing to release")
        return
    git(root, "checkout", "-q", "-B", BRANCH)
    apply(root, releases)
    git(root, "add", "-A")
    git(root, "-c", "user.name=jarvis-voice release", "-c", "user.email=release@git.apj.dev",
        "commit", "-q", "-m", TITLE)
    git(root, "push", "-q", "--force", "origin", f"HEAD:refs/heads/{BRANCH}")

    body = "Merging this PR releases (`.github/workflows/release-please.yml`, `scripts/release/`):\n\n" + "\n".join(
        f"<details><summary>{r.component}: {r.old} → {r.new}</summary>\n\n{r.notes}</details>\n" for r in releases
    )
    api = _forgejo()
    open_prs = api.call("GET", "/pulls?state=open&limit=50") or []
    mine = [p for p in open_prs if p.get("head", {}).get("ref") == BRANCH]
    if mine:
        api.call("PATCH", f"/pulls/{mine[0]['number']}", {"title": TITLE, "body": body})
        print(f"updated release PR #{mine[0]['number']}")
    else:
        pr = api.call("POST", "/pulls", {"base": "main", "head": BRANCH, "title": TITLE, "body": body})
        print(f"opened release PR #{pr['number']}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("command", choices=["plan", "tag", "release-pr"])
    ap.add_argument("--root", type=Path, default=Path.cwd())
    args = ap.parse_args(argv)
    try:
        if args.command == "plan":
            for r in plan(args.root, _url(), datetime.now(UTC).date()):
                print(f"{r.component}: {r.old} -> {r.new} ({len(r.commits)} commits)")
        elif args.command == "tag":
            cmd_tag(args.root)
        else:
            cmd_release_pr(args.root)
    except (ReleaseError, subprocess.CalledProcessError) as e:
        detail = getattr(e, "stderr", "") or ""
        print(f"::error::{e} {detail}".strip(), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
