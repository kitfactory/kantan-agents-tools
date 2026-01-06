from kantan_agents import Agent, ToolRulesMode, get_context_with_tool_rules


def main() -> None:
    agent = Agent(
        name="tools-agent",
        instructions="Use kantan_web_search to find references.",
        model="gpt-5-mini",  # モデルを明示 / Explicit model.
    )

    context = get_context_with_tool_rules(ToolRulesMode.RECOMMENDED)  # 推奨ルールを作成 / Build recommended rules.
    context["tool_rules"]["allow"] = ["kantan_web_search"]  # 検索のみ許可 / Allow search only.
    context["tool_rules"]["params"] = {
        "kantan_web_search": {
            "query": {"type": "string", "minLength": 1, "maxLength": 80},  # 検索語の制限 / Query validation.
            "max_results": {"type": "integer", "minimum": 1, "maximum": 5},  # 件数制限 / Result count limit.
            "policy": {"allowed_domains": ["example.com"], "search_provider": "auto"},  # 許可ドメイン / Allowed domains.
            "limits": {"max_fetch_bytes": 512000, "max_output_chars": 20000, "max_matches": 200},  # 出力上限 / Output limits.
            "request_id": "req-001",  # 追跡ID / Request ID.
        }
    }

    result = agent.run("Search for kantan-agents.", context=context)
    print(result["result"].final_output)  # 結果を表示 / Print the result.


if __name__ == "__main__":
    main()
