# kantan-agents-tools

P0 tool pack for kantan-agents (Web/Browser/FS/Exec).  
All tool usage is controlled through `tool_rules` for consistent safety and reproducibility.

## Install

```bash
uv sync
```

If you use browser tools, install Playwright.

```bash
python -m playwright install chromium
```

## Quick Start (Agent)
kantan-agents discovers tool providers via entry points.  
Use `tool_rules` to allow tools and to configure validation + tool settings.

```python
import os
from kantan_agents import Agent, ToolRulesMode, get_context_with_tool_rules

os.environ.setdefault("OPENAI_DEFAULT_MODEL", "gpt-5-mini")

agent = Agent(
    name="tools-agent",
    instructions="Use kantan_web_search to find references.",
)

context = get_context_with_tool_rules(ToolRulesMode.RECOMMENDED)
context["tool_rules"]["allow"] = ["kantan_web_search"]
context["tool_rules"]["params"] = {
    "kantan_web_search": {
        "max_results": {"type": "integer", "minimum": 1, "maximum": 5},
        "policy": {"allowed_domains": ["example.com"], "search_provider": "auto"},
        "limits": {"max_fetch_bytes": 512000, "max_output_chars": 20000, "max_matches": 200},
        "request_id": "req-001",
    }
}

result = agent.run("Search for kantan-agents.", context=context)
print(result["result"].final_output)
```

Notes:
- `tool_rules.params` is used for both input validation and tool settings.
- Reserved keys for tool settings: `policy` / `limits` / `tracer` / `request_id`.

## Direct Call (Non-agent)

```python
from kantan_agents_tools import default_toolset

toolset = default_toolset()
print(toolset.fs_list("."))
```

## Testing

```bash
uv run pytest
```

## Docs
- `docs/tool_usage.md`
- `docs/spec.md`
- `docs/architecture.md`
