# Proposal Automation Overview

- `proposals/` — Add a new subdirectory on a feature branch to kick off the proposal flow.
- `.github/workflows/proposal.yml` — Watches non-`main` pushes, detects the new `proposals/<name>` directory (exactly one per push), and calls `_agent.yml` with that directory.
- `.github/workflows/_agent.yml` — Checks out the repo, installs `uv` plus the Task runner, copies `proposals/<name>` into `agents/proposals/workspace`, runs `task run`, syncs results back, commits, pushes, and creates/updates the PR. Requires `OPENROUTER_API_KEY` and `OPENAI_API_KEY`.
- `agents/proposals/Taskfile.yml` — Defines the tasks: `run` launches `uv run agent.py -p PROMPT.txt`, `chat` opens an interactive session, and `clean` clears the workspace.
- `agents/proposals/agent.py` — Current agent entry point. Uses `FastAgent` with MCP servers, but today only writes `workspace/hello.txt`; extend `main()` for real behavior.
- `agents/proposals/fastagent.config.yaml` — Configures default model, logging, and MCP servers (`git`, `search`, `time`, `filesystem`, `fetch`, `thinking`) for the agent runtime.

# Steps To Create Draft Proposal
- Make new branch
- Make new directory in the proposals dir and add documents that might be useful - transcripts, notes, special instructions
- Push the branch
- The workflow described above will write a draft proposal, commit it, and make a PR.
