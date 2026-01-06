# Step 7: Command execution (shell_run)

Sample case: Run only approved commands and inspect the output.  
How: Build a `ToolContext` with `allowed_commands` and call `shell_run`.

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
