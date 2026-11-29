"""Guard: CI artifact actions stay on v3.

Forgejo's artifact service is GHES-style and does not support actions/upload-artifact@v4
(or download-artifact@v4): web-ci run #347 passed all tests but failed on the v4 upload
steps. Keep every workflow on v3 or lower.
"""

import re
from pathlib import Path

WORKFLOWS = Path(__file__).resolve().parents[2] / ".github" / "workflows"
ARTIFACT_USES = re.compile(r"uses:\s*actions/(upload|download)-artifact@v(\d+)")


def test_workflows_exist():
    assert list(WORKFLOWS.glob("*.yml")), f"no workflows found in {WORKFLOWS}"


def test_artifact_actions_are_v3_or_lower():
    offenders = [
        f"{wf.name}:{n}: {m.group(0)}"
        for wf in sorted(WORKFLOWS.glob("*.y*ml"))
        for n, line in enumerate(wf.read_text().splitlines(), 1)
        if (m := ARTIFACT_USES.search(line)) and int(m.group(2)) > 3
    ]
    assert not offenders, "artifact actions @v4+ are unsupported on Forgejo:\n" + "\n".join(offenders)
