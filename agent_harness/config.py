"""Configuration helpers for agent-harness."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


DEFAULT_CONFIG_PATH = Path("agent_harness.yaml")


@dataclass
class ModelConfig:
    provider: str
    model: str


@dataclass
class HarnessConfig:
    features_file: str
    progress_file: str
    init_cmd: str
    max_steps: int
    model: ModelConfig


def load_config(path: str | Path = DEFAULT_CONFIG_PATH) -> HarnessConfig:
    """Load configuration from YAML, returning a dataclass instance."""
    with Path(path).open() as fh:
        raw: dict[str, Any] = yaml.safe_load(fh)
    model_cfg = raw.get("model", {})
    return HarnessConfig(
        features_file=raw.get("features_file", "feature_list.json"),
        progress_file=raw.get("progress_file", "agent-progress.md"),
        init_cmd=raw.get("init_cmd", "bash init.sh"),
        max_steps=int(raw.get("max_steps", 50)),
        model=ModelConfig(
            provider=model_cfg.get("provider", "anthropic"),
            model=model_cfg.get("model", "claude-3.5-sonnet"),
        ),
    )
