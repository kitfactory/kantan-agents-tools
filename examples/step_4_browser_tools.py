from kantan_agents import Agent, ToolRulesMode, get_context_with_tool_rules


def main() -> None:
    agent = Agent(
        name="tools-agent",
        instructions="Use browser tools only. Do not answer from memory.",  # ツール利用を明示 / Require tool use.
        model="gpt-5-mini",  # モデルを明示 / Explicit model.
    )

    context = get_context_with_tool_rules(ToolRulesMode.RECOMMENDED)  # 推奨ルールを作成 / Build recommended rules.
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


if __name__ == "__main__":
    main()
