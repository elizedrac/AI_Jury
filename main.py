from jury import AnthropicJuryMember, GeminiJuryMember, OpenAIJuryMember


def run_jury(prompt: str | None = None) -> list[dict[str, str]]:
    members = [OpenAIJuryMember(), AnthropicJuryMember(), GeminiJuryMember()]
    results = []
    for member in members:
        results.append(
            {
                "name": member.get_name(),
                "initial_prompt": member.get_initial_prompt(),
                "memory": member.get_memory_as_string(),
            }
        )
    return results


def main() -> None:
    results = run_jury()
    for member in results:
        print(f"Loaded jury member: {member['name']}")
        print(f"Initial prompt: {member['initial_prompt']}")
        print(f"Memory: {member['memory']}")

if __name__ == "__main__":
    main()