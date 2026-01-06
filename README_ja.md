# kantan-agents-tools

kantan-agents から直ぐに利用できる基礎ツール（Web/Browser/FS/Exec）を提供するパッケージです。  
すべてのツールは `tool_rules` で制御し、安全性と再現性を揃えます。

## どんな困りごとを解決するか
- kantan-agents で直ぐに使える基礎ツールが揃っておらず、導入に時間がかかる
- ツールごとに I/F や設定がバラバラで学習コストが高い
- エージェントが想定外のパス/ドメイン/コマンドに触れてしまう不安がある
- どこまで実行されたか、どんな制限が効いたかを後から追いづらい

kantan-agents-tools は、kantan-agents に直ぐに利用できる基礎ツールを揃え、
素早く使い始められるのがポイントです。  
さらに `tool_rules` による **許可/拒否・入力バリデーション・ポリシー/制限の集中管理** で、
安全に「調査 → 取得 → 操作 → 編集 → 実行」を繰り返せる状態を作ります。

## ツール一覧
### Web
- `kantan_web_search`: 検索結果の URL 候補を返す
- `kantan_web_fetch`: URL から HTML/テキストを取得する
- `kantan_web_extract`: HTML から本文を抽出する

### Browser
- `kantan_browser_open`: 動的ページを開いて `page_id` を返す
- `kantan_browser_act`: クリック/入力/待機などの操作を実行する
- `kantan_browser_extract`: DOM からテキスト/リンク/表を抽出する

### FileSystem
- `kantan_fs_list`: ディレクトリを列挙する
- `kantan_fs_search`: ファイル内容を検索する
- `kantan_fs_read`: ファイルを安全に読み取る
- `kantan_fs_write`: ファイルを作成/上書き/追記する
- `kantan_fs_apply_patch`: unified diff を適用する

### Exec
- `kantan_shell_run`: コマンドを実行する

## kantanスタックについて
kantan スタックは、LLM 実行・エージェント・ツール・アプリを薄いレイヤーで分離する構成です。

- `kantan-llm`: LLM 呼び出しを最小の I/F で統一する層
- `kantan-agents`: エージェント実行と `tool_rules` の運用を担う層
- `kantan-agents-tools`: 基礎ツール群（本パッケージ）を提供する層
- あなたのアプリ: 業務ロジックやワークフローを実装する層

それぞれの層を独立させることで、**安全性** と **再現性** を保ちながら差し替えや拡張を行えます。

## インストール

```bash
# 基本ツールを追加 / Add core tools.
uv add kantan-agents kantan-agents-tools

# ブラウザ系ツールを使う場合 / When using browser tools.
uv add playwright
python -m playwright install chromium
```

## クイックスタート（Agent）
kantan-agents は entry-point から tool provider を自動収集します。  
`tool_rules` で許可ツールの指定と入力バリデーション、tool 設定を行います。

```python
from kantan_agents import Agent, ToolRulesMode, get_context_with_tool_rules

agent = Agent(
    name="tools-agent",
    instructions="Use kantan_web_search to find references.",
    model="gpt-5-mini",  # モデルを明示 / Explicit model.
)

context = get_context_with_tool_rules(ToolRulesMode.RECOMMENDED)  # 推奨ルールを作成 / Build recommended rules.
context["tool_rules"]["allow"] = ["kantan_web_search"]  # 検索のみ許可 / Allow search only.
context["tool_rules"]["params"] = {
    "kantan_web_search": {
        "max_results": {"type": "integer", "minimum": 1, "maximum": 5},  # 入力バリデーション / Input validation.
        "policy": {"allowed_domains": ["example.com"], "search_provider": "auto"},  # 許可ドメイン / Allowed domains.
        "limits": {"max_fetch_bytes": 512000, "max_output_chars": 20000, "max_matches": 200},  # 出力上限 / Output limits.
        "request_id": "req-001",  # 追跡ID / Request ID.
    }
}

result = agent.run("Search for kantan-agents.", context=context)
print(result["result"].final_output)  # 結果を表示 / Print result.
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
