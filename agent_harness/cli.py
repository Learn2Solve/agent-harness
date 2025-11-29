"""Command line interface for agent-harness."""
from __future__ import annotations

import argparse
import subprocess
import sys
from typing import Callable

from agent_harness import __version__
from agent_harness.config import load_config
from agent_harness.scaffold import scaffold


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agent-harness",
        description="Lightweight long-running harness for coding agents.",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"agent-harness {__version__}",
        help="Show the agent-harness version and exit.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Generate harness scaffolding files.")
    init_parser.set_defaults(func=handle_init)

    run_parser = subparsers.add_parser("run", help="Run the agent orchestrator loop.")
    run_parser.add_argument(
        "--max-steps",
        type=int,
        default=None,
        help="Limit the number of orchestrator steps for this run.",
    )
    run_parser.set_defaults(func=handle_run)

    return parser


def handle_init(_: argparse.Namespace) -> int:
    """Scaffold default harness files in current directory."""
    created = scaffold()
    if created:
        print(f"[init] Created: {', '.join(created)}")
    else:
        print("[init] All files already exist, nothing created.")
    return 0


def handle_run(args: argparse.Namespace) -> int:
    """Run the agent orchestrator loop."""
    from agent_harness.agents.cli_agent import CLIAgent
    from agent_harness.orchestrator import Orchestrator

    cfg = load_config()
    max_steps = args.max_steps or cfg.max_steps

    print(f"[run] Running init command: {cfg.init_cmd}")
    result = subprocess.run(cfg.init_cmd, shell=True)
    if result.returncode != 0:
        print(f"[run] Init command failed with code {result.returncode}")
        return result.returncode

    agent = CLIAgent(provider=cfg.model.provider)
    orchestrator = Orchestrator(cfg=cfg, agent=agent, max_steps=max_steps)
    orchestrator.run()
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    handler: Callable[[argparse.Namespace], int] = args.func
    return handler(args)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
