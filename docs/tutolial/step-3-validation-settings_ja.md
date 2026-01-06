# Step 3: バリデーションと tool 設定を足す

サンプル事例: 検索語を短く制限し、最大 5 件まで・許可ドメインのみで検索させたい。  
実現方法: `tool_rules.params` に **入力バリデーション** と **policy/limits** を追加する。

```python
# Step 2 の context に追加 / Add this to the context from Step 2.
context["tool_rules"]["params"] = {
    "kantan_web_search": {
        "query": {"type": "string", "minLength": 1, "maxLength": 80},  # 検索語の制限 / Query validation.
        "max_results": {"type": "integer", "minimum": 1, "maximum": 5},  # 件数制限 / Result count limit.
        "policy": {"allowed_domains": ["example.com"], "search_provider": "auto"},  # 許可ドメイン / Allowed domains.
        "limits": {"max_fetch_bytes": 512000, "max_output_chars": 20000, "max_matches": 200},  # 出力上限 / Output limits.
        "request_id": "req-001",  # 追跡ID / Request ID.
    }
}
```

注意:
- tool 設定の予約キーは `policy` / `limits` / `tracer` / `request_id` です。
- 予約キーと tool 入力名は衝突させないでください。
