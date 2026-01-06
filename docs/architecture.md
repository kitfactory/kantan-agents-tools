# kantan-agents-tools アーキテクチャ設計（P0）

## 1. レイヤー構造と責務
- Interface（Tool I/F）: ツールの入出力を受け取り、共通ポリシー/ログ/エラー処理を呼び出す
- Application: ツールごとのユースケース実行（入力整形、アダプタ呼び出し、結果整形）
- Domain: ポリシー評価、結果の正規化、共通エラー整形などのコアロジック
- Infrastructure: Web検索/HTTP取得/ブラウザ/FS/シェルなど外部依存の実装
- Tool名は `kantan_*` の命名に統一し、OpenAI の tool 名制約に合わせる

## 2. 依存方向
Interface → Application → Domain → Infrastructure
- 逆方向の依存は禁止（Infrastructure から上位層への参照を避ける）

## 3. 主要インターフェース（I/F）

### 3.1 共通（kantan-agents Context 連携）
```python
# Agent context は dict で渡される / Agent context is a dict.
context = {
    "tool_rules": {
        "allow": [...],
        "deny": [...],
        "params": {
            "kantan_web_search": {
                "policy": {...},
                "limits": {...},
                "request_id": "str",
            }
        },
    },
    "result": {...},
    "history": [...],
}

# ToolContext は context["tool_rules"]["params"][tool_name] から構築する / ToolContext is built from context["tool_rules"]["params"][tool_name].
tool_context = ToolContext(
    request_id="str",
    policy=PolicyEvaluator(PolicyConfig(...)),
    tracer=TraceWriter(),
    limits=Limits(...),
)

class PolicyEvaluator:
    def evaluate(self, action: "PolicyAction") -> "PolicyDecision":
        ...

class TraceWriter:
    def record(self, event: "TraceEvent") -> None:
        ...
```

### 3.2 Web
```python
class WebSearchProvider:
    def search(self, query: str, max_results: int | None, recency: str | None,
               domains_allow: list[str] | None, domains_block: list[str] | None) -> list["SearchResult"]:
        ...

class WebFetcher:
    def fetch(self, url: str, headers: dict[str, str] | None, method: str, timeout_ms: int | None) -> "FetchResult":
        ...

class WebExtractor:
    def extract(self, html: str, mode: str, max_chars: int | None) -> "ExtractResult":
        ...
```

### 3.3 Browser
```python
class BrowserAdapter:
    def open(self, url: str, viewport: "Viewport" | None, timeout_ms: int | None) -> "BrowserPage":
        ...

    def act(self, page_id: str, actions: list["BrowserAction"], timeout_ms: int | None) -> "BrowserActResult":
        ...

    def extract(self, page_id: str, selectors: list[str] | None, extract: list[str]) -> "BrowserExtractResult":
        ...
```

### 3.4 FileSystem
```python
class FileSystemAdapter:
    def list(self, path: str, glob: str | None, recursive: bool, max_entries: int | None) -> list["FsEntry"]:
        ...

    def search(self, root: str, pattern: str, file_glob: str | None, max_matches: int | None) -> list["FsMatch"]:
        ...

    def read(self, path: str, range: "LineRange" | None, head: int | None, tail: int | None,
             max_bytes: int | None) -> "FsReadResult":
        ...

    def write(self, path: str, text: str, mode: str) -> "FsWriteResult":
        ...

    def apply_patch(self, patch: str, strip: int | None) -> "FsPatchResult":
        ...
```

### 3.5 Exec
```python
class ShellAdapter:
    def run(self, cmd: str | list[str], cwd: str | None, env: dict[str, str] | None,
            timeout_ms: int | None) -> "ShellRunResult":
        ...
```

## 4. データ構造（最小）
- `Limits`: `max_read_bytes`, `max_write_bytes`, `max_output_chars`, `max_fetch_bytes`, `max_matches`
- `ToolContext`: `policy`, `limits`, `tracer`, `request_id`（`context["tool_rules"]["params"][tool_name]` から構築）
- `PolicyConfig`: `allowed_read_paths`, `allowed_write_paths`, `allowed_domains`, `blocked_domains`,
  `allowed_commands`, `blocked_commands`, `search_provider`, `respect_gitignore`, `excluded_dir_names`
- `PolicyAction`: `action_type`, `path`, `url`, `command`, `cwd`
- `PolicyDecision`: `allowed: bool`, `reason: str`
- `TraceEvent`: `tool_name`, `request_id`, `args_summary`, `elapsed_ms`, `result_summary`, `error`

## 5. ログ/エラー方針
- エラーは統一IDで返す
- 例: `[kt][E001] Policy denied: {reason}`
- 内部例外は `KT-E008` に正規化し、`detail` は最小限にする

## 6. 依存の差し替え
- Web検索/Browser/Fetch/FS/Shell はアダプタ差し替え可能
- Provider依存は Infrastructure に閉じ込める
