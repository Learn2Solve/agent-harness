"""Command line interface for agent-harness."""
from __future__ import annotations

import argparse
from typing import Callable

from agent_harness import __version__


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
    """Placeholder for the init command implementation."""
    print("[init] Scaffolding harness files... (implementation pending)")
    return 0


def handle_run(args: argparse.Namespace) -> int:
    """Placeholder for the run command implementation."""
    max_steps = f" (max steps: {args.max_steps})" if args.max_steps else ""
    print(f"[run] Starting orchestrator{max_steps}... (implementation pending)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    handler: Callable[[argparse.Namespace], int] = args.func
    return handler(args)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
