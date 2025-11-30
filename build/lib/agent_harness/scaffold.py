"""Scaffolding templates for agent-harness init."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

DEFAULT_CONFIG = """\
features_file: feature_list.json
progress_file: agent-progress.md
init_cmd: bash init.sh
max_steps: 50
model:
  provider: claude  # or "codex"
"""

DEFAULT_FEATURES = """\
{
  "tasks": [
    {
      "id": "feat_001",
      "title": "Set up project skeleton",
      "description": "Create basic structure and make init.sh pass.",
      "status": "todo",
      "notes": ""
    }
  ]
}
"""

DEFAULT_INIT_SH = """\
#!/usr/bin/env bash
set -e
echo "[init.sh] Environment ready."
"""


def default_progress() -> str:
    date = datetime.now().strftime("%Y-%m-%d")
    return f"# Agent Progress Log\n\n- [{date}] Initialized harness.\n"


def scaffold(base: Path | None = None) -> list[str]:
    """Create default harness files. Returns list of created file names."""
    base = base or Path.cwd()
    created = []

    files = {
        "agent_harness.yaml": DEFAULT_CONFIG,
        "feature_list.json": DEFAULT_FEATURES,
        "agent-progress.md": default_progress(),
        "init.sh": DEFAULT_INIT_SH,
    }

    for name, content in files.items():
        path = base / name
        if path.exists():
            continue
        path.write_text(content)
        if name == "init.sh":
            path.chmod(0o755)
        created.append(name)

    return created
