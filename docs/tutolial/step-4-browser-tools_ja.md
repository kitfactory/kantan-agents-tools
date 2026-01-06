# Step 4: JS ページをブラウザで開いて抽出する

サンプル事例: JS で描画されるページの本文を抽出したい。  
実現方法: ブラウザ系ツールを許可し、プロンプトで「必ずツールを使う」ことを明示する。

```python
context["tool_rules"]["allow"] = [
    "kantan_browser_open",
    "kantan_browser_act",
    "kantan_browser_extract",
]  # ブラウザ系を許可 / Allow browser tools.

result = agent.run(
    "Open https://example.com. You must call kantan_browser_open, then kantan_browser_act to wait for rendering, then kantan_browser_extract. Do not answer without tool calls.",
    context=context,
)
print(result["result"].final_output)  # 抽出結果を表示 / Print the extracted text.
```
