# Step 1: Install and prepare the environment

Sample case: Start a new project and safely install dependencies and browser runtime.  
How: Use `uv add` to add required packages, and install Playwright only when you need browser tools.

```bash
# 基本ツールを追加 / Add core tools.
uv add kantan-agents kantan-agents-tools

# ブラウザ系ツールを使う場合 / When using browser tools.
uv add playwright
python -m playwright install chromium
```
