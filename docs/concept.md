# kantan-agents-tools 概念設計（P0）

## 1. 目的
kantan-agents に対して、エージェント実行で頻出する **基本ツール（P0）** を提供し、
「調査 → 取得 → 操作 → 編集 → 実行」の一連を **最小の学習コスト・高い再現性・安全性**で行えるようにする。

## 2. 想定ユーザーと困りごと
- 想定ユーザー: kantan-agents の利用者（開発者/運用者/エージェント設計者）
- 困りごと: ツールI/Fがバラバラで学習コストが高い、再現性が低い、誤爆編集や漏えいが怖い

## 3. ユースケース
- Webの情報を検索 → 取得 → 本文化して利用
- JS必須ページを開く → 操作 → DOM抽出
- ローカル作業で安全に探索/読込/差分編集
- テスト/ビルド/整形などの実行

## 4. 使用ライブラリ（候補、P0）
- HTTP取得: `httpx`（または `requests`）
- HTML抽出: `beautifulsoup4` / `readability-lxml` 等
- ブラウザ自動化: `playwright`
- 構造化データ: `pydantic`
- 検索バックエンド: 差し替え可能なアダプタ（Tavily 等を想定）
- .gitignore 判定: `pathspec`

## 5. ソフトウェア全体設計の概要
- 各ツールは共通の Policy / Trace / Error 規約に従う薄いI/F
- 実装はアダプタ差し替え可能にし、プロバイダ依存を局所化
- 返却値は構造化JSONで統一し、巨大データは上限で切る
- ツール設定は `context["tool_rules"]["params"][tool_name]` から受け取る

## 6. 機能一覧（Spec ID 付き）
| Spec ID | 機能 | 概要 | 依存 | MVP | フェーズ |
|---|---|---|---|---|---|
| F-COM-01 | Policy強制 | パス/容量/ネットワーク/コマンド制限の評価 | なし | P0 | P0 |
| F-COM-02 | 監査ログ/Trace | tool名・時間・結果サイズ・エラーの記録 | F-COM-01 | P0 | P0 |
| F-COM-03 | エラー規約 | 統一エラー種別とメッセージ形式 | F-COM-01 | P0 | P0 |
| F-COM-04 | 構造化返却 | JSON構造＋truncated付与 | F-COM-01 | P0 | P0 |
| F-WEB-01 | web_search | 検索結果のURL候補列挙 | F-COM-01 | P0 | P0 |
| F-WEB-02 | web_fetch | URLのHTML/テキスト取得 | F-COM-01 | P0 | P0 |
| F-WEB-03 | web_extract | HTMLから本文抽出 | F-WEB-02 | P0 | P0 |
| F-BR-01 | browser_open | 動的ページを開く | F-COM-01 | P0 | P0 |
| F-BR-02 | browser_act | クリック/入力/待機などを実行 | F-BR-01 | P0 | P0 |
| F-BR-03 | browser_extract | DOMからテキスト/リンク/表を抽出 | F-BR-01 | P0 | P0 |
| F-FS-01 | fs_list | ディレクトリ列挙/グロブ | F-COM-01 | P0 | P0 |
| F-FS-02 | fs_search | grep相当の全文検索 | F-COM-01 | P0 | P0 |
| F-FS-03 | fs_read | 範囲読みの安全読取 | F-COM-01 | P0 | P0 |
| F-FS-04 | fs_write | 作成/上書き/追記 | F-COM-01 | P0 | P0 |
| F-FS-05 | fs_apply_patch | unified diff 適用 | F-COM-01 | P0 | P0 |
| F-FS-06 | gitignore尊重 | fs_list/fs_search で .gitignore を尊重 | F-FS-01/F-FS-02 | P0 | P0 |
| F-EX-01 | shell_run | コマンド実行 | F-COM-01 | P0 | P0 |

## 7. MVPとフェーズ分け
- P0: 本ドキュメントの全機能
- P1: `shell_session`、git操作、ドキュメント生成/図表レンダリング
- P2: 汎用HTTPクライアントや外部API統合

## 8. 合意事項（更新時に確認）
- Spec ID とフェーズは本書を基準とする
- P0の範囲変更は、`docs/spec.md` と `docs/architecture.md` の更新を必須とする
