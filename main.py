from jury import AnthropicJuryMember, GeminiJuryMember, OpenAIJuryMember

def create_jury(num_jury_members) -> list[JuryMember]:
    members = []
    for i in range(num_jury_members):
        if i % 3 == 0:
            members.append(OpenAIJuryMember())
        elif i % 3 == 1:
            members.append(AnthropicJuryMember())
        else:
            members.append(GeminiJuryMember())
    return members

def run_jury(prompt: str | None = None) -> list[dict[str, str]]:
    members = create_jury(12)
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