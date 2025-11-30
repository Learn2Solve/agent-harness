"""Orchestrator loop for coordinating agent steps."""
from __future__ import annotations

from typing import TYPE_CHECKING, Any

from agent_harness.state import (
    append_progress,
    apply_file_edits,
    load_tasks,
    read_progress_tail,
    save_tasks,
)

if TYPE_CHECKING:
    from agent_harness.agents.base import BaseAgent
    from agent_harness.config import HarnessConfig


class Orchestrator:
    """Coordinates the agent loop: pick task, run agent, apply results."""

    def __init__(
        self,
        *,
        cfg: HarnessConfig,
        agent: BaseAgent,
        max_steps: int | None = None,
    ) -> None:
        self.cfg = cfg
        self.agent = agent
        self.max_steps = max_steps

    def run(self) -> None:
        """Run the orchestrator loop."""
        steps = 0
        while self.max_steps is None or steps < self.max_steps:
            tasks = load_tasks(self.cfg.features_file)
            task = pick_next_task(tasks)

            if not task:
                print("[orchestrator] No remaining tasks. Done.")
                break

            print(f"[orchestrator] Step {steps + 1}: working on '{task.get('title', task.get('id'))}'")

            progress_tail = read_progress_tail(self.cfg.progress_file)
            result = self.agent.run_step(task, tasks, progress_tail)

            self._apply_task_update(tasks, result["task_update"])
            save_tasks(self.cfg.features_file, tasks)

            written = apply_file_edits(result.get("file_edits", []))
            if written:
                print(f"[orchestrator] Wrote files: {', '.join(written)}")

            if result.get("progress_entry"):
                append_progress(self.cfg.progress_file, result["progress_entry"])

            steps += 1

        print(f"[orchestrator] Completed {steps} steps.")

    def _apply_task_update(
        self, tasks: list[dict[str, Any]], update: dict[str, Any]
    ) -> None:
        """Update matching task in place."""
        task_id = update.get("id")
        for t in tasks:
            if t.get("id") == task_id:
                t.update(update)
                return
        tasks.append(update)


def pick_next_task(tasks: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the first task that is not done."""
    for task in tasks:
        if task.get("status") in ("todo", "in-progress"):
            return task
    return None
