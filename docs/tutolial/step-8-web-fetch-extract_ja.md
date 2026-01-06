# Step 8: 取得と抽出（web_fetch/web_extract）

サンプル事例: HTML を取得して本文だけを抽出したい。  
実現方法: ローカルの簡易サーバで HTML を配信し、`web_fetch` → `web_extract` の順で処理する。

```python
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from kantan_agents_tools import default_toolset


class _Handler(BaseHTTPRequestHandler):
    body = b"<html><body><h1>Hello</h1><p>Sample</p></body></html>"
    content_type = "text/html; charset=utf-8"

    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Type", self.content_type)
        self.send_header("Content-Length", str(len(self.body)))
        self.end_headers()
        self.wfile.write(self.body)

    def log_message(self, format: str, *args) -> None:
        return


def _start_server() -> tuple[ThreadingHTTPServer, threading.Thread]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    thread = threading.Thread(target=server.serve_forever)
    thread.daemon = True
    thread.start()
    return server, thread


def main() -> None:
    server, thread = _start_server()
    try:
        toolset = default_toolset()  # 既定ポリシーを使用 / Use default policy.
        url = f"http://127.0.0.1:{server.server_port}/"
        fetched = toolset.web_fetch(url)  # HTML 取得 / Fetch HTML.
        extracted = toolset.web_extract(fetched["body"])  # 本文抽出 / Extract main text.
        print(extracted["text"])
    finally:
        server.shutdown()
        thread.join()


if __name__ == "__main__":
    main()
```
