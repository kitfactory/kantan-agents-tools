from __future__ import annotations

import os

from kantan_agents import Agent

from kantan_agents_tools import KantanToolProvider


def main() -> None:
    os.environ.setdefault("OPENAI_DEFAULT_MODEL", "gpt-5-mini")
    provider = KantanToolProvider()
    agent = Agent(
        name="tools-smoke",
        instructions="You are a tool-using agent. Always call kantan_fs_list and then report entry count.",
        tools=provider.list_tools(),
    )
    context = {
        "tools": {
            "policy": {"allowed_read_paths": [os.getcwd()]},
        }
    }
    result = agent.run("List the current directory and report the entry count only.", context=context)
    print(result["result"])


if __name__ == "__main__":
    main()
