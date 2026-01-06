# kantan-agents-tools

kantan-agents から利用する P0 ツール群（Web/Browser/FS/Exec）を提供するパッケージです。  
すべてのツールは `tool_rules` で制御し、安全性と再現性を揃えます。

## インストール

```bash
uv sync
```

ブラウザ系を使う場合は Playwright をインストールします。

```bash
python -m playwright install chromium
```

## クイックスタート（Agent）
kantan-agents は entry-point から tool provider を自動収集します。  
`tool_rules` で許可ツールの指定と入力バリデーション、tool 設定を行います。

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

注意:
- `tool_rules.params` は「入力バリデーション」と「tool 設定」の両方で使います。
- tool 設定の予約キーは `policy` / `limits` / `tracer` / `request_id` です。

## 直接呼び出し（非エージェント）

```python
from kantan_agents_tools import default_toolset

toolset = default_toolset()
print(toolset.fs_list("."))
```

## テスト

```bash
uv run pytest
```

## ドキュメント
- `docs/tool_usage.md`
- `docs/spec.md`
- `docs/architecture.md`
