"""Orchestrator loop for coordinating agent steps."""
from __future__ import annotations

from typing import Iterable


class Orchestrator:
    """Skeleton orchestrator to be expanded in future iterations."""

    def __init__(self, *, max_steps: int | None = None) -> None:
        self.max_steps = max_steps

    def run(self) -> None:
        """Run the orchestrator loop (placeholder)."""
        steps = 0
        while self.max_steps is None or steps < self.max_steps:
            print(f"[orchestrator] Step {steps + 1}: implementation pending")
            steps += 1
            if self.max_steps is not None and steps >= self.max_steps:
                break


def pick_next_task(tasks: Iterable[object]) -> object | None:
    """Placeholder for task selection logic."""
    for task in tasks:
        return task
    return None
