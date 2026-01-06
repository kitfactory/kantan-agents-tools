# Step 5: Direct call (non-agent)

Sample case: Find only lines with "ERROR" in local logs.  
How: Use `default_toolset()` and call just the tools you need.

```python
from kantan_agents_tools import default_toolset

toolset = default_toolset()  # CWD を基準にポリシーを構築 / Build policy from the current directory.
result = toolset.fs_search(".", "ERROR")  # ログ内のキーワード検索 / Search for keyword in logs.
print(result["matches"][:3])  # 先頭だけ表示 / Show the first few matches.
```
