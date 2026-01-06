# Step 6: File operations (list/read/write/apply_patch)

Sample case: Create a memo in a temp folder and replace its content.  
How: Use `default_toolset(cwd=...)` to scope allowed paths, then call `fs_write` -> `fs_read` -> `fs_apply_patch`.

```python
from pathlib import Path
import tempfile

from kantan_agents_tools import default_toolset


def main() -> None:
    with tempfile.TemporaryDirectory() as temp_dir:
        toolset = default_toolset(cwd=temp_dir)  # 作業ディレクトリを限定 / Restrict to the temp directory.
        target = Path(temp_dir) / "memo.txt"

        write_result = toolset.fs_write(str(target), "old\n", "overwrite")  # 書き込み / Write a file.
        print(write_result)

        list_result = toolset.fs_list(temp_dir)  # 一覧取得 / List entries.
        print(list_result["entries"])

        read_result = toolset.fs_read(str(target))  # 読み取り / Read the file.
        print(read_result["text"])

        patch = (
            f"--- {target}\n"
            f"+++ {target}\n"
            "@@ -1,1 +1,1 @@\n"
            "-old\n"
            "+new\n"
        )
        patch_result = toolset.fs_apply_patch(patch)  # 差分適用 / Apply patch.
        print(patch_result)

        updated = toolset.fs_read(str(target))  # 変更確認 / Verify update.
        print(updated["text"])


if __name__ == "__main__":
    main()
```
