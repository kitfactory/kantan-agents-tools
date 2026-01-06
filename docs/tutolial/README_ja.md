# kantan-agents-tools チュートリアル（v0.1.1）

このチュートリアルは、Step ごとの文書に分割しています。
各 Step には「サンプル事例 / 実現方法 / コメント付きコード」を載せています。

## 前提
- `OPENAI_API_KEY` が設定済み
- Tavily を使う場合は `TAVILY_API_KEY` を設定
- ブラウザ系ツールを使う場合は Playwright をインストール
- モデルは Agent の `model` 引数で指定する（例: `gpt-5-mini`）

## ステップ一覧
- Step 1: インストールと環境準備（`step-1-install_ja.md`）
- Step 2: 最小の検索エージェントを動かす（`step-2-minimal-agent_ja.md`）
- Step 3: バリデーションと tool 設定を足す（`step-3-validation-settings_ja.md`）
- Step 4: JS ページをブラウザで開いて抽出する（`step-4-browser-tools_ja.md`）
- Step 5: 直接呼び出し（非エージェント）（`step-5-direct-toolset_ja.md`）
- Step 6: ファイル操作（list/read/write/apply_patch）（`step-6-fs-basics_ja.md`）
- Step 7: コマンド実行（shell_run）（`step-7-shell-run_ja.md`）
- Step 8: 取得と抽出（web_fetch/web_extract）（`step-8-web-fetch-extract_ja.md`）

## 参考
- トラブルシュート（`troubleshooting_ja.md`）
