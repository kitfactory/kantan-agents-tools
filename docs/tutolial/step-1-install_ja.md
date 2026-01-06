# Step 1: インストールと環境準備

サンプル事例: 新しいプロジェクトで、安全に依存関係とブラウザ環境を整える。  
実現方法: `uv add` で必要パッケージを追加し、ブラウザ系が必要なら Playwright を入れてブラウザをインストールする。

```bash
# 基本ツールを追加 / Add core tools.
uv add kantan-agents kantan-agents-tools

# ブラウザ系ツールを使う場合 / When using browser tools.
uv add playwright
python -m playwright install chromium
```
