# Step 3: Add validation and tool settings

Sample case: Limit the query length, restrict results to 5, and allow only specific domains.  
How: Add input validation plus `policy` and `limits` under `tool_rules.params`.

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

Notes:
- Reserved keys for tool settings: `policy` / `limits` / `tracer` / `request_id`.
- Do not use reserved keys as tool input names.
