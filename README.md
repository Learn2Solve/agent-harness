# agent-harness

**Lightweight long‑running harness for coding agents.**  
Turn any codebase into an auto‑iterating workspace for Claude / GPT / Gemini‑style coding agents.
Inspired by [this blog post](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents).

Instead of manually babysitting your coding agent in an IDE, `agent-harness` gives you:

- A tiny on-disk **state machine** (`feature_list.json`, progress log, `init.sh`)
- A simple **orchestrator loop** that:
  - Picks the next task
  - Calls your coding agent
  - Applies file edits
  - Runs tests
  - Updates progress

So you can do:

```bash
pip install agent-harness

cd your-project
agent-harness init      # scaffold harness files
agent-harness run       # let the agent iterate for N steps
agent-harness status    # see what’s done / in progress / todo
