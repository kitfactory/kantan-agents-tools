from kantan_agents import Agent, ToolRulesMode, get_context_with_tool_rules


def main() -> None:
    agent = Agent(
        name="tools-agent",
        instructions="Use kantan_web_search to find references.",
        model="gpt-5-mini",  # モデルを明示 / Explicit model.
    )

    context = get_context_with_tool_rules(ToolRulesMode.RECOMMENDED)  # 推奨ルールを作成 / Build recommended rules.
    context["tool_rules"]["allow"] = ["kantan_web_search"]  # 検索のみ許可 / Allow search only.

    result = agent.run("Search for kantan-agents.", context=context)
    print(result["result"].final_output)  # 結果を表示 / Print the result.


if __name__ == "__main__":
    main()
