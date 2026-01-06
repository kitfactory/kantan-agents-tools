# Step 5: 直接呼び出し（非エージェント）

サンプル事例: ローカルのログから「ERROR」を含む行だけ拾いたい。  
実現方法: `default_toolset()` でツールを直接呼び出し、必要な関数だけ使う。

```python
from kantan_agents_tools import default_toolset

toolset = default_toolset()  # CWD を基準にポリシーを構築 / Build policy from the current directory.
result = toolset.fs_search(".", "ERROR")  # ログ内のキーワード検索 / Search for keyword in logs.
print(result["matches"][:3])  # 先頭だけ表示 / Show the first few matches.
```
