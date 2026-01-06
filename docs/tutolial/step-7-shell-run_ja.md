# Step 7: コマンド実行（shell_run）

サンプル事例: 許可したコマンドだけを実行し、出力を確認したい。  
実現方法: `allowed_commands` を指定した `ToolContext` を用意して `shell_run` を呼ぶ。

```python
import sys
import tempfile

from kantan_agents_tools import ToolContext, Toolset
from kantan_agents_tools.policy import Limits, PolicyConfig, PolicyEvaluator
from kantan_agents_tools.trace import NullTraceWriter


def build_context(base_dir: str) -> ToolContext:
    policy = PolicyEvaluator(
        PolicyConfig(
            allowed_read_paths=[base_dir],
            allowed_write_paths=[base_dir],
            allowed_commands=[sys.executable],  # 許可コマンドを限定 / Restrict allowed commands.
        )
    )
    limits = Limits(max_output_chars=20000)
    return ToolContext(request_id="example", policy=policy, tracer=NullTraceWriter(), limits=limits)


def main() -> None:
    with tempfile.TemporaryDirectory() as temp_dir:
        toolset = Toolset(build_context(temp_dir))
        result = toolset.shell_run(
            [sys.executable, "-c", "print('hello')"],
            cwd=temp_dir,
        )
        print(result["stdout"])  # 標準出力を確認 / Check stdout.


if __name__ == "__main__":
    main()
```
