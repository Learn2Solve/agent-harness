"""CLI-based agent using claude or codex commands."""
from __future__ import annotations

import json
import subprocess
from typing import Any

from .base import BaseAgent, CodingResult


PROMPT_TEMPLATE = """\
You are a coding agent working within agent-harness.

Current task:
{task}

All tasks:
{tasks}

Recent progress:
{progress}

Respond with ONLY valid JSON matching this schema:
{{
  "task_update": {{"id": "<task_id>", "status": "todo|in-progress|done", "notes": "<optional>"}},
  "file_edits": [{{"path": "<relative_path>", "content": "<full_file_content>"}}],
  "progress_entry": "<one-line summary of what you did>"
}}

Guidelines:
- Set status to "in-progress" if partially done, "done" if complete
- file_edits should contain the complete file content, not patches
- Keep progress_entry concise (one sentence)
"""


class CLIAgent(BaseAgent):
    """Agent that uses claude or codex CLI tools."""

    def __init__(self, provider: str = "claude") -> None:
        self.provider = provider

    def run_step(
        self,
        task: dict[str, Any],
        tasks: list[dict[str, Any]],
        progress_tail: str,
    ) -> CodingResult:
        prompt = PROMPT_TEMPLATE.format(
            task=json.dumps(task, indent=2),
            tasks=json.dumps(tasks, indent=2),
            progress=progress_tail,
        )

        output = self._call_cli(prompt)
        if output is None:
            return self._error_result(task, f"{self.provider} CLI call failed")

        return self._parse_response(task, output)

    def _call_cli(self, prompt: str) -> str | None:
        if self.provider == "claude":
            cmd = ["claude", "-p", prompt]
        elif self.provider == "codex":
            cmd = ["codex", "exec", prompt]
        else:
            print(f"[agent] Unknown provider: {self.provider}")
            return None

        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"[agent] CLI error: {result.stderr[:200]}")
            return None
        return result.stdout

    def _parse_response(self, task: dict[str, Any], output: str) -> CodingResult:
        text = output.strip()
        
        # Try to extract JSON from markdown code blocks
        if "```json" in text:
            start = text.find("```json") + 7
            end = text.find("```", start)
            if end > start:
                text = text[start:end].strip()
        elif "```" in text:
            start = text.find("```") + 3
            end = text.find("```", start)
            if end > start:
                text = text[start:end].strip()

        try:
            parsed = json.loads(text)
            return CodingResult(
                task_update=parsed.get("task_update", {"id": task.get("id"), "status": "todo"}),
                file_edits=parsed.get("file_edits", []),
                progress_entry=parsed.get("progress_entry", ""),
            )
        except json.JSONDecodeError:
            print(f"[agent] Failed to parse response:\n{output[:500]}")
            return self._error_result(task, "Invalid JSON response from model")

    def _error_result(self, task: dict[str, Any], message: str) -> CodingResult:
        print(f"[agent] {message}")
        return CodingResult(
            task_update={"id": task.get("id"), "status": "todo", "notes": message},
            file_edits=[],
            progress_entry=f"Error: {message}",
        )
