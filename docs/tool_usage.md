# kantan-agents-tools ツール利用ガイド（v0.1.1）

## 1. 目的
kantan-agents から P0 ツール群（Web/Browser/FS/Exec）を安全に利用するためのガイドです。
tool 固有のポリシー/制限は `context["tool_rules"]["params"][ツール名]` で指定します。

## 2. 前提/環境変数
- `OPENAI_API_KEY`: 必須（実LLM実行）
- `TAVILY_API_KEY`: Tavily 検索を使う場合のみ
- モデルは Agent の `model` 引数で指定する（例: `gpt-5-mini`）

## 3. インストール

```bash
# 基本ツールを追加 / Add core tools.
uv add kantan-agents kantan-agents-tools

# ブラウザ系ツールを使う場合 / When using browser tools.
uv add playwright
python -m playwright install chromium
```

## 4. ツール名（OpenAI tool 名制約に準拠）
OpenAI の tool 名制約に合わせ、`kantan_*` の命名に統一しています。

- `kantan_web_search`
- `kantan_web_fetch`
- `kantan_web_extract`
- `kantan_browser_open`
- `kantan_browser_act`
- `kantan_browser_extract`
- `kantan_fs_list`
- `kantan_fs_search`
- `kantan_fs_read`
- `kantan_fs_write`
- `kantan_fs_apply_patch`
- `kantan_shell_run`

## 5. kantan-agents からの利用（推奨）
kantan-agents は entry-point から tool provider を自動収集します。`kantan-agents-tools` をインストール済みなら
`tools=` を指定せずに利用できます。明示的に tools を渡したい場合は `KantanToolProvider().list_tools()` を指定します。

```python
from kantan_agents import Agent, ToolRulesMode, get_context_with_tool_rules

agent = Agent(
    name="tools-agent",
    instructions="Use kantan_web_search to find references.",
    model="gpt-5-mini",  # モデルを明示 / Explicit model.
)

context = get_context_with_tool_rules(ToolRulesMode.RECOMMENDED)
context["tool_rules"]["allow"] = ["kantan_web_search"]
context["tool_rules"]["params"] = {
    "kantan_web_search": {
        "max_results": {"type": "integer", "minimum": 1, "maximum": 5},
        "policy": {
            "allowed_domains": ["example.com"],
            "search_provider": "auto",
        },
        "limits": {
            "max_fetch_bytes": 512000,
            "max_output_chars": 20000,
            "max_matches": 200,
        },
        "request_id": "req-001",
    },
}

result = agent.run("Search for kantan-agents.", context=context)
print(result["result"].final_output)
```

### `context["tool_rules"]` の役割
- `allow` / `deny`: kantan-agents 側の実行許可
- `params`: tool 入力のバリデーションと tool 実装設定（`policy`/`limits`/`tracer`/`request_id`）

### `tool_rules.params` の使い分け
`tool_rules.params` は 2 つの目的で使われます。

- 入力バリデーション: kantan-agents が JSON Schema 最小サブセットで検証します
- tool 実装設定: kantan-agents-tools が `policy`/`limits`/`tracer`/`request_id` を参照します

注意点:
- `policy`/`limits`/`tracer`/`request_id` は tool 実装側の予約キーです
- 予約キーはバリデーション対象外なので、tool 入力名と衝突しないようにしてください

## 6. 直接呼び出し（非エージェント）

```python
from kantan_agents_tools import default_toolset

toolset = default_toolset()
print(toolset.fs_list("."))
```

## 7. 代表的な tool policy 設定
以下の例は `context["tool_rules"]["params"][ツール名]` の指定例です。

### 7.1 ファイルの許可範囲
```python
{
    "tool_rules": {
        "params": {
            "kantan_fs_read": {
                "policy": {
                    "allowed_read_paths": ["/path/to/project"],
                }
            },
            "kantan_fs_write": {
                "policy": {
                    "allowed_write_paths": ["/path/to/project"],
                }
            },
        }
    }
}
```

### 7.2 コマンド許可
```python
{
    "tool_rules": {
        "params": {
            "kantan_shell_run": {
                "policy": {
                    "allowed_commands": ["echo", "pytest"],
                }
            }
        }
    }
}
```

### 7.3 検索プロバイダ
```python
{
    "tool_rules": {
        "params": {
            "kantan_web_search": {
                "policy": {
                    "search_provider": "tavily",
                }
            }
        }
    }
}
```

### 7.4 .gitignore の扱い
`fs_list` / `fs_search` はデフォルトで .gitignore を尊重します。  
無視したい場合は `policy.respect_gitignore=false` を指定します。

```python
{
    "tool_rules": {
        "params": {
            "kantan_fs_list": {
                "policy": {
                    "respect_gitignore": False,
                }
            },
            "kantan_fs_search": {
                "policy": {
                    "respect_gitignore": False,
                }
            }
        }
    }
}
```

## 8. 返却形式（概要）
- 成功: ツールごとの構造化JSON
- 失敗: `{ ok: false, error: { id, type, message }, truncated?: bool }`

## 9. 入力正規化（LLM function calling 対策）
kantan-agents から tool が呼ばれる際、入力は以下のルールで正規化されます。

- 予約キー `policy` / `limits` / `tracer` / `request_id` は tool 入力から除外
- 代表的な別名キーを正規の引数名へ変換（例: `file_path` → `path`, `command` → `cmd`, `pageId` → `page_id`）
- `timeout` / `timeout_sec` などは秒指定として扱い、`timeout_ms` に換算
- `actions` / `selectors` / `extract` / `domains_*` は単一値を配列へ昇格
- `kantan_browser_act` の action 内は `action/type`・`css/selector`・`value/text`・`timeout` などを正規化
- 値の表記ゆれを補正（例: `fs_write.mode` の `w` → `overwrite`, `web_fetch.method` の `get` → `GET`）
- 未知キーは無視（必須キーが欠落している場合は `INVALID_ARGUMENT`）

代表的な別名（抜粋）:

- `kantan_web_search.query`: `q`, `search_term`, `keyword`
- `kantan_web_fetch.url`: `uri`, `link`, `href`
- `kantan_browser_act.actions`: `action`, `steps`, `ops`
- `kantan_fs_read.range`: `line_range`, `lineRange`
- `kantan_fs_write.text`: `content`, `body`
- `kantan_shell_run.cmd`: `command`, `argv`, `command_line`
