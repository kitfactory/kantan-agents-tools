# kantan-agents-tools 仕様書（P0）

## 1. 前提
- 対象は P0 ツールのみ
- 返却は構造化JSONを基本とする
- すべてのツールで Policy / Trace / Error 規約を適用する
- ツール名は `kantan_*` の命名に統一する

## 2. 共通仕様

### 2.1. Policyを評価する場合、拒否時は POLICY_DENIED を返す（Spec ID: F-COM-01）
- Given: ツール呼び出しに Policy が設定されている
- When: 引数が Policy に違反する
- Then: `POLICY_DENIED` を返し、処理を実行しない

### 2.2. 監査ログ/Trace を記録する（Spec ID: F-COM-02）
- Given: ツール呼び出しが行われる
- When: 実行が完了する（成功/失敗/拒否を含む）
- Then: `tool_name` / `request_id` / `args_summary` / `elapsed_ms` / `result_summary` / `error` を記録する

### 2.3. エラー規約に従い統一形式で返す（Spec ID: F-COM-03）
- Given: エラーが発生する
- When: 例外や失敗が発生する
- Then: 例外をそのまま投げず、`error` オブジェクトに変換して返す

### 2.4. 構造化返却と truncation を行う（Spec ID: F-COM-04）
- Given: 返却内容が上限を超える
- When: `max_*` 制約に抵触する
- Then: 返却を切り詰め、`truncated: true` を付与する

### 2.5. `context["tool_rules"]["params"][tool_name]` が指定される場合、設定を参照する（Spec ID: F-COM-01）
- Given: `context["tool_rules"]["params"][tool_name]` が指定される
- When: ツールを実行する
- Then: `policy` / `limits` / `tracer` / `request_id` を参照して動作する

## 3. Web

### 3.1. web_search にクエリを渡した場合、URL候補を返す（Spec ID: F-WEB-01）
- Given: `query` が指定される
- When: `web_search` を実行する
- Then: `results` に `{title, url, snippet, source?, published_at?}` を配列で返す

### 3.2. `TAVILY_API_KEY` がある場合、Tavily を優先して検索する（Spec ID: F-WEB-01）
- Given: 環境変数 `TAVILY_API_KEY` が設定されている
- When: `web_search` を実行する
- Then: Tavily Search を利用して検索結果を返す

### 3.3. `TAVILY_API_KEY` が無い場合、DuckDuckGo を利用する（Spec ID: F-WEB-01）
- Given: 環境変数 `TAVILY_API_KEY` が設定されていない
- When: `web_search` を実行する
- Then: DuckDuckGo Search を利用して検索結果を返す

### 3.4. `context["tool_rules"]["params"][tool_name]["policy"]` で `search_provider` を指定した場合、その指定を優先する（Spec ID: F-WEB-01）
- Given: `context["tool_rules"]["params"][tool_name]["policy"]` に `search_provider` が設定されている（`auto`/`tavily`/`duckduckgo`）
- When: `web_search` を実行する
- Then: `search_provider` の指定に従い検索プロバイダを選択する

### 3.5. `search_provider=tavily` で `TAVILY_API_KEY` が無い場合、INVALID_ARGUMENT を返す（Spec ID: F-WEB-01）
- Given: `context["tool_rules"]["params"][tool_name]["policy"]` の `search_provider` が `tavily` で、`TAVILY_API_KEY` が設定されていない
- When: `web_search` を実行する
- Then: `INVALID_ARGUMENT` を返す

### 3.6. web_search の結果数上限を強制する（Spec ID: F-WEB-01）
- Given: `max_results` が指定される
- When: 結果が上限を超える
- Then: `max_results` 件に切り詰め、`truncated: true` を返す

### 3.7. web_fetch でURLを取得した場合、本文とメタ情報を返す（Spec ID: F-WEB-02）
- Given: `url` が指定される
- When: `web_fetch` を実行する
- Then: `{status, final_url, content_type, body, bytes, truncated}` を返す

### 3.8. web_fetch で allowed_domains を評価する（Spec ID: F-WEB-02）
- Given: `allowed_domains` が設定されている
- When: `url` が許可ドメイン外
- Then: `POLICY_DENIED` を返す

### 3.9. web_extract でHTMLを与えた場合、本文を抽出する（Spec ID: F-WEB-03）
- Given: `html` が指定される
- When: `web_extract` を実行する
- Then: `{title?, text, markdown?, excerpt?, truncated}` を返す

### 3.10. web_extract は抽出失敗時に簡易抽出へフォールバックする（Spec ID: F-WEB-03）
- Given: 抽出アルゴリズムが失敗する
- When: `web_extract` を実行する
- Then: タグ除去による簡易抽出を行い、`text` を返す

## 4. Browser

### 4.1. browser_open で動的ページを開いた場合、page_id を返す（Spec ID: F-BR-01）
- Given: `url` が指定される
- When: `browser_open` を実行する
- Then: `{page_id, final_url, title?}` を返す

### 4.2. browser_act で操作を渡した場合、実行結果を返す（Spec ID: F-BR-02）
- Given: `page_id` と `actions` が指定される
- When: `browser_act` を実行する
- Then: `{ok, logs[], state_hint?, truncated}` を返す

### 4.3. browser_act が失敗した場合、失敗した action を返す（Spec ID: F-BR-02）
- Given: `actions` のいずれかが失敗する
- When: `browser_act` を実行する
- Then: `logs` に失敗 action の要約を含める

### 4.4. browser_extract でDOMを抽出した場合、指定種別の結果を返す（Spec ID: F-BR-03）
- Given: `page_id` と `extract` が指定される
- When: `browser_extract` を実行する
- Then: `{text?, links?, tables?, truncated}` を返す

## 5. FileSystem

### 5.1. fs_list でディレクトリを列挙した場合、entries を返す（Spec ID: F-FS-01）
- Given: `path` が指定される
- When: `fs_list` を実行する
- Then: `entries: [{path, type, size?, mtime?}]` を返す

### 5.2. fs_search で検索した場合、matches を返す（Spec ID: F-FS-02）
- Given: `root` と `pattern` が指定される
- When: `fs_search` を実行する
- Then: `matches: [{path, line, col?, preview, context_before?, context_after?}]` を返す

### 5.3. fs_read で範囲指定した場合、指定範囲の text を返す（Spec ID: F-FS-03）
- Given: `range` または `head` / `tail` が指定される
- When: `fs_read` を実行する
- Then: `{text, encoding?, truncated}` を返す

### 5.4. fs_write で mode=overwrite を指定した場合、上書きする（Spec ID: F-FS-04）
- Given: `path` と `text` が指定される
- When: `fs_write` を `mode=overwrite` で実行する
- Then: `{ok, bytes_written}` を返す

### 5.5. fs_apply_patch で unified diff を渡した場合、適用結果を返す（Spec ID: F-FS-05）
- Given: `patch` が指定される
- When: `fs_apply_patch` を実行する
- Then: `{applied_files:[...], rejects?:[{path, reason}], ok}` を返す

### 5.6. fs_list は .gitignore を尊重する（Spec ID: F-FS-06）
- Given: `policy.respect_gitignore=true` で .gitignore が存在する
- When: `fs_list` を実行する
- Then: .gitignore に一致するエントリは除外する

### 5.7. fs_search は .gitignore を尊重する（Spec ID: F-FS-06）
- Given: `policy.respect_gitignore=true` で .gitignore が存在する
- When: `fs_search` を実行する
- Then: .gitignore に一致するファイル/ディレクトリは検索対象外にする

### 5.8. respect_gitignore=false の場合、.gitignore を無視する（Spec ID: F-FS-06）
- Given: `policy.respect_gitignore=false` が指定される
- When: `fs_list` / `fs_search` を実行する
- Then: .gitignore に一致しても除外しない

## 6. Exec

### 6.1. shell_run でコマンドを実行した場合、stdout/stderr を返す（Spec ID: F-EX-01）
- Given: `cmd` が指定される
- When: `shell_run` を実行する
- Then: `{exit_code, stdout, stderr, truncated}` を返す

### 6.2. shell_run で許可外コマンドの場合、POLICY_DENIED を返す（Spec ID: F-EX-01）
- Given: `allowed_commands` が設定されている
- When: `cmd` が許可外
- Then: `POLICY_DENIED` を返す

## 7. 入力バリデーション

### 7.1. 必須項目が欠落した場合、INVALID_ARGUMENT を返す
- Given: 必須項目が未指定
- When: 各ツールを実行する
- Then: `INVALID_ARGUMENT` を返す

### 7.2. 上限値超過時は種別に応じて TOO_LARGE または truncation を返す
- Given: `max_*` 制約を超過する
- When: 各ツールを実行する
- Then: 入力/取得/書き込みサイズの超過は `TOO_LARGE` を返し、出力や件数は切り詰めて `truncated: true` を返す

### 7.3. tool_rules.params のバリデーションは kantan-agents のエラーで返す
- Given: `tool_rules.params` に type/enum/minLength/maxLength/pattern/minimum/maximum が設定されている
- When: tool 入力が条件に違反する
- Then: kantan-agents の E11/E12/E13/E14/E15/E16/E17 を返す

## 8. エラー/メッセージ一覧

| Error ID | type | message（実装と完全一致） |
|---|---|---|
| KT-E001 | POLICY_DENIED | [kt][E001] Policy denied: {reason} |
| KT-E002 | NOT_FOUND | [kt][E002] Not found: {target} |
| KT-E003 | INVALID_ARGUMENT | [kt][E003] Invalid argument: {detail} |
| KT-E004 | TIMEOUT | [kt][E004] Timeout: {detail} |
| KT-E005 | TOO_LARGE | [kt][E005] Too large: {detail} |
| KT-E006 | NETWORK_ERROR | [kt][E006] Network error: {detail} |
| KT-E007 | EXEC_ERROR | [kt][E007] Exec error: {detail} |
| KT-E008 | INTERNAL_ERROR | [kt][E008] Internal error: {detail} |

## 9. エラー返却形式
- `{ ok: false, error: { id, type, message }, truncated?: bool }`
