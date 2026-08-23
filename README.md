# TrueForge Incident Responder

This repository contains a starter TrueForge incident-response setup with:

- a basic `agent.json` manifest
- a system prompt for the incident workflow
- a local MCP monitoring server

## Prerequisites

- Python 3.11+ recommended
- Node.js and `npx`
- GitHub CLI if you want to publish or manage the repo from the command line

## Setup

1. Clone the repository:

```bash
git clone <repo-url>
cd trueforge-incident-responder
```

2. If you plan to run Python code locally, create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install any Python dependencies you add later:

```bash
pip install -r requirements.txt
```

## Run TrueForge

Run the local TrueForge app with:

```bash
npx @truefoundry/trueforge
```

In this project, the app was confirmed to start successfully and listen on:

- `http://localhost:8790`

## Local MCP Server

The repo also includes a sample monitoring MCP server:

- file: `src/mcp_servers/monitoring/server.py`
- host: `127.0.0.1`
- port: `8000`
- endpoint: `http://127.0.0.1:8000/mcp`

That server exposes a read-only `get_alert(alert_id)` tool that returns mocked alert data for the incident workflow.

## Qodo

Qodo repository configuration lives in [`.pr_agent.toml`](/Users/smritis/Documents/ChatGPT/trueforge-incident-responder/.pr_agent.toml).

This enables the GitHub PR review commands:

- `/agentic_describe`
- `/agentic_review`

## Project Files

- `agent/agent.json` - agent skeleton and MCP wiring
- `agent/SYSTEM_PROMPT.md` - incident-response system prompt
- `src/mcp_servers/monitoring/server.py` - sample monitoring MCP server
- `.pr_agent.toml` - Qodo repository configuration

## Notes

- GitHub repository names cannot include spaces, so the public repo uses the slug `trueforge-incident-responder`.
- This is still a starter repo, so update the README as the project grows.
