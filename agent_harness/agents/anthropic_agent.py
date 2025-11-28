"""Anthropic coding agent skeleton."""
from __future__ import annotations

from typing import Any, Dict, List

from .base import BaseAgent, CodingResult


SYSTEM_PROMPT = """
You are a coding agent working within agent-harness.
Return ONLY JSON that matches the CodingResult schema.
""".strip()


class AnthropicAgent(BaseAgent):
    """Placeholder Anthropic agent implementation."""

    def __init__(self, model: str = "claude-3.5-sonnet") -> None:
        self.model = model

    def run_step(
        self, task: Dict[str, Any], tasks: List[Dict[str, Any]], progress_tail: str
    ) -> CodingResult:
        # For now, return a stub result to keep the interface stable.
        return CodingResult(
            task_update={"id": task.get("id"), "status": "todo"},
            file_edits=[],
            progress_entry=f"Pending implementation for task {task.get('id', 'unknown')}.",
        )
