# kantan-agents-tools 計画（P0 / v0.1.1）

## 前提/環境変数
- `OPENAI_API_KEY`: 実LLMテスト用（必須）
- `TAVILY_API_KEY`: Tavily検索を使う場合（任意）
- モデルは Agent の `model` 引数で指定する（例: `gpt-5-mini`）

## ドキュメント
- [x] docs/concept.md をテンプレートに合わせてドラフト作成
- [x] docs/spec.md をドラフト作成
- [x] docs/architecture.md をドラフト作成
- [x] docs/plan.md を作成
- [x] concept の機能一覧/Spec ID/フェーズについて合意
- [x] spec のエラーID/メッセージについて合意
- [x] Context/Policy が kantan-agents 側で管理される前提に合わせて docs を更新

## 実装（kantan-agents Context/Policy 連携）
- [x] tool 名を固定し、名前空間を付ける（`kantan_fs_list` など）
- [x] tool provider を実装し、`kantan_agents.tools` の entry-point で配布
- [x] `context["tool_rules"]["params"][tool_name]` の構成（policy/limits/tracer）を受け取るI/Fへ移行
- [x] `tool_rules.params[tool_name].policy.search_provider` を指定できるように統合
- [x] 既存ツール実装のエラー形式/上限処理が spec と一致することを再確認

## テスト（実LLMでの実経路）
- [x] Agent 経由で `web_search` を実行（Tavily優先）
- [x] Agent 経由で `web_search` を実行（環境変数無し時のDuckDuckGo）
- [x] `web_fetch` → `web_extract` の最短ループを実行
- [x] `browser_open` → `browser_act` → `browser_extract` を実行（Playwright 実動作）
- [x] `fs_list` / `fs_read` / `fs_write` / `fs_apply_patch` を実行
- [x] `shell_run` の allow/deny を含む動作確認
- [x] `tool_rules.params` のバリデーション（type/enum/min/max/pattern）

## テスト（ローカル/ユニット）
- [x] `tool_rules.params` 経由の ToolContext マージ（request_id/limits/policy/tracer）
- [x] `fs_list` / `fs_read` / `fs_write` / `fs_apply_patch` のローカル検証
- [x] `fs_search` の正規表現検索
- [x] `shell_run` の allow/deny 判定
- [x] `web_fetch` → `web_extract` のローカルHTTP検証
- [x] `web_search` の provider バリデーション（invalid/tavily key missing）

## kantan-agents v0.1.3 追従対応
- [x] `kantan-agents` の依存下限を v0.1.3 に更新（`pyproject.toml`）
- [x] `docs/tool_usage.md` に entry-point 連携と `get_context_with_tool_rules` の運用を追記
- [x] `docs/tool_usage.md` に `tool_rules.params` の用途（入力バリデーション + tool 設定）を明記
- [x] `KantanToolProvider.get_tool_rules` を実装し、`allow/deny/params` を提供
- [x] `get_tool_rules` のユニットテストを追加
- [x] `uv run pytest` を実行して確認

## .gitignore 既定無視対応
- [x] `pathspec` を依存に追加
- [x] `PolicyConfig.respect_gitignore` を追加
- [x] `fs_list` / `fs_search` が .gitignore を尊重するよう実装
- [x] ドキュメント（concept/spec/architecture/tool_usage）を更新
- [x] .gitignore 挙動のテストを追加
