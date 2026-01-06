# Step 4: Open a JS-rendered page and extract text

Sample case: Extract main text from a JS-rendered page.  
How: Allow browser tools and explicitly require tool usage in the prompt.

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
