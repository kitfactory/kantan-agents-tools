# kantan-agents-tools Tutorial (v0.1.1)

This tutorial walks through a minimal tool-enabled workflow using kantan-agents-tools.

## Prerequisites
- `OPENAI_API_KEY` is set
- `OPENAI_DEFAULT_MODEL` is set to `gpt-5-mini`
- `TAVILY_API_KEY` is set if you want Tavily search

## Step 1: Install

```bash
uv sync
python -m playwright install chromium
```

## Step 2: Run a tool-enabled Agent
Tool providers are discovered via entry points. Use `tool_rules` to allow tools.

```python
from kantan_agents import Agent, ToolRulesMode, get_context_with_tool_rules

agent = Agent(
    name="tools-agent",
    instructions="Use kantan_web_search to find references.",
)

context = get_context_with_tool_rules(ToolRulesMode.RECOMMENDED)
context["tool_rules"]["allow"] = ["kantan_web_search"]

result = agent.run("Search for kantan-agents.", context=context)
print(result["result"].final_output)
```

## Step 3: Add validation and tool settings
`tool_rules.params` is used for both input validation and tool settings.

```python
context["tool_rules"]["params"] = {
    "kantan_web_search": {
        "max_results": {"type": "integer", "minimum": 1, "maximum": 5},
        "policy": {"allowed_domains": ["example.com"], "search_provider": "auto"},
        "limits": {"max_fetch_bytes": 512000, "max_output_chars": 20000, "max_matches": 200},
        "request_id": "req-001",
    }
}
```

Notes:
- Reserved keys for tool settings: `policy` / `limits` / `tracer` / `request_id`.
- Avoid using reserved keys as tool input names.

## Step 4: Browser tools (optional)

```python
context["tool_rules"]["allow"] = ["kantan_browser_open", "kantan_browser_act", "kantan_browser_extract"]

result = agent.run("Open example.com and extract the page text.", context=context)
print(result["result"].final_output)
```

## Step 5: Direct toolset (non-agent)

```python
from kantan_agents_tools import default_toolset

toolset = default_toolset()
print(toolset.fs_list("."))
```

## Troubleshooting
- Tool not allowed: confirm `tool_rules.allow` / `tool_rules.deny`.
- Validation errors: confirm `tool_rules.params` rules match tool inputs.
- Browser errors: ensure Playwright is installed and accessible.
