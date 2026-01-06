from kantan_agents_tools import default_toolset


def main() -> None:
    toolset = default_toolset()  # CWD を基準にポリシーを構築 / Build policy from the current directory.
    result = toolset.fs_search(".", "ERROR")  # ログ内のキーワード検索 / Search for keyword in logs.
    print(result["matches"][:3])  # 先頭だけ表示 / Show the first few matches.


if __name__ == "__main__":
    main()
