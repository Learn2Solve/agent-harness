# agent-harness

**Long-running harness for coding agents.** Turn any repo into an auto-iterating agent workspace.

## Quickstart

```bash
pip install agent-harness

cd your-project
agent-harness init
agent-harness run --max-steps 20
```

## What ships in the harness?
- Minimal CLI (`agent-harness init` / `agent-harness run`).
- On-disk state: `agent_harness.yaml`, `feature_list.json`, `agent-progress.md`, and `init.sh`.
- Pluggable agent layer (starting with Claude) and an orchestrator loop.

## Configuration snippets
- `agent_harness.yaml` example:
  ```yaml
  features_file: feature_list.json
  progress_file: agent-progress.md
  init_cmd: bash init.sh
  max_steps: 50
  model:
    provider: anthropic
    model: claude-3.5-sonnet
  ```
- `feature_list.json` example:
  ```json
  {"tasks": [{"id": "feat_001", "title": "Set up project skeleton", "description": "Create basic structure and make init.sh pass.", "status": "todo", "notes": ""}]}
  ```

## Next steps (MVP todo)
- Fill in `agent-harness init` to scaffold default files.
- Implement orchestrator loop and wire up Anthropic agent.
- Document API key setup and richer examples.
- Add tests and a demo `init.sh` workflow.
