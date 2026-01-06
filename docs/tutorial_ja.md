# kantan-agents-tools チュートリアル（v0.1.1）

このチュートリアルでは、kantan-agents-tools を使った最小のツール実行フローを説明します。

## 前提
- `OPENAI_API_KEY` が設定済み
- `OPENAI_DEFAULT_MODEL` は `gpt-5-mini`
- Tavily を使う場合は `TAVILY_API_KEY` を設定

## Step 1: インストール

```bash
uv sync
python -m playwright install chromium
```

## Step 2: ツールを使う Agent を動かす
tool provider は entry-point から自動収集されます。`tool_rules` で許可ツールを指定します。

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

## Step 3: バリデーションと tool 設定を追加する
`tool_rules.params` は「入力バリデーション」と「tool 設定」の両方に使います。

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

注意:
- tool 設定の予約キーは `policy` / `limits` / `tracer` / `request_id` です。
- 予約キーと tool 入力名は衝突させないでください。

## Step 4: ブラウザ系ツール（任意）

```python
context["tool_rules"]["allow"] = ["kantan_browser_open", "kantan_browser_act", "kantan_browser_extract"]

result = agent.run("Open example.com and extract the page text.", context=context)
print(result["result"].final_output)
```

## Step 5: 直接呼び出し（非エージェント）

```python
from kantan_agents_tools import default_toolset

toolset = default_toolset()
print(toolset.fs_list("."))
```

## トラブルシュート
- tool が使えない: `tool_rules.allow` / `tool_rules.deny` を確認する
- バリデーションエラー: `tool_rules.params` のルールと tool 入力を合わせる
- browser エラー: Playwright がインストールされているか確認する
