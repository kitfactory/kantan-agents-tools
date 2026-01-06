# kantan-agents-tools Tutorial (v0.1.1)

This tutorial is split into one document per step.
Each step includes a sample case, how to implement it, and commented code.

## Prerequisites
- `OPENAI_API_KEY` is set
- `TAVILY_API_KEY` is set if you want Tavily search
- Install Playwright if you use browser tools
- Set the model via the Agent `model` argument (e.g., `gpt-5-mini`)

## Step list
- Step 1: Install and prepare the environment (`step-1-install.md`)
- Step 2: Run a minimal search agent (`step-2-minimal-agent.md`)
- Step 3: Add validation and tool settings (`step-3-validation-settings.md`)
- Step 4: Open a JS-rendered page and extract text (`step-4-browser-tools.md`)
- Step 5: Direct call (non-agent) (`step-5-direct-toolset.md`)
- Step 6: File operations (list/read/write/apply_patch) (`step-6-fs-basics.md`)
- Step 7: Command execution (shell_run) (`step-7-shell-run.md`)
- Step 8: Fetch and extract (web_fetch/web_extract) (`step-8-web-fetch-extract.md`)

## Reference
- Troubleshooting (`troubleshooting.md`)
