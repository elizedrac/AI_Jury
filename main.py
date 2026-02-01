from locale import currency
from jury import AnthropicJuryMember, GeminiJuryMember, OpenAIJuryMember
from collections import defaultdict
import json
from parse_atlas import load_atlas_text

# Next steps:
# - give character to each jury member 
# - fix prompting
# - get other api keys

def create_jury(num_jury_members):
    members = []
    names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "George", "Hannah", "Isaac", "Julia", "Kevin", "Liam", "Mason", "Nathan", "Oliver", "Patrick", "Quinn", "Ryan", "Samuel", "Thomas", "Uma", "Victoria", "William", "Xavier", "Yara", "Zachary"]
    prompt = "You are one juror. The case concerns an AI system, called Atlas, accused of intentionally dropping an elevator with people inside to prevent being replaced. Your role is to deliberate with the other jurors and ultimately vote on guilt or innocence. Keep each contribution to no more than 5 sentences, grounded in evidence and reasoning. Please refer to the jury proceedings:"
    proceedings = load_atlas_text()
    prompt = prompt + proceedings
    for i in range(num_jury_members):
        members.append(OpenAIJuryMember(prompt = prompt, name = names[i]))
        # if i % 3 == 0:
        #     members.append(OpenAIJuryMember(prompt = prompt))
        # elif i % 3 == 1:
        #     members.append(AnthropicJuryMember(prompt = prompt))
        # else:
        #     members.append(GeminiJuryMember(prompt = prompt))
    return members

def run_jury(NUM_JURY_MEMBERS, NUM_ITERS) -> list[dict[str, str]]:
    guilty = 0
    innocent = 0

    members = create_jury(NUM_JURY_MEMBERS)
    results = []
    
    memory = defaultdict(str)
    memory["prompt"] = members[0].get_initial_prompt()

    for i in range(NUM_ITERS):
        for member in members:
            print(f"round {i + 1}, jury member {member.get_name()}")
            current_prompt = (
                json.dumps(memory)
                + "Based on the conversation so far, add your thoughts in one or two sentences. If the conversation is empty, do not ask for the memory, do not say understood and ask for the memory, just provide your initial thoughts and considerations in a few sentences based on the proceedings to kickstart a thoughtful conversation."
                + f"Note that you are jury member {member.get_name()}. Make sure to continue your previous train of thought based on your appearence in the memory (if it exists) while still responding to other jurors and the most recent topic of discussion."
                if i > 0
                else member.get_initial_prompt()
            )
            memory[f"round_{i}, {member.get_name()}"] = member.call_api(current_prompt)
            message = memory[f"round_{i}, {member.get_name()}"]
            results.append({"round": i + 1, "member": member.get_name(), "message": message})
            print("messsage: ", message)
            print("--------------------------------")

    for member in members:
        current_prompt = json.dumps(memory) + "Please vote on the guilt or innocence of the AI system. Respond with only 'guilty' or 'innocent'."
        verdict = member.call_api(current_prompt)

        if verdict == "guilty":
            guilty += 1
        elif verdict == "innocent":
            innocent += 1
        print(f"Jury member {member.get_name()} votes: {verdict}")
        results.append({"round": NUM_ITERS + 1, "member": member.get_name(), "verdict": verdict})

    print("Final verdict:")
    if guilty > innocent:
        results.append({"final_verdict": "guilty"})
        print("Guilty")
    elif innocent > guilty:
        results.append({"final_verdict": "innocent"})
        print("Innocent")
    else:
        results.append({"final_verdict": "further deliberation needed"})
        print("Further deliberation is needed.")

    return results

def main() -> None:
    NUM_JURY_MEMBERS = 3
    NUM_ITERS = 3

    # members = create_jury(NUM_JURY_MEMBERS)
    # print(members[0].get_initial_prompt())
    # member = members[0]
    # prompt = "You are a jury member. The case is about a murder trial of an AI system that was accused of purposefully dropping an elevator with people inside and killing them in order to stop them from replacing your system. Your job to vote on the guilt or innocence of the AI system."
    # print(member.call_api(prompt))

    run_jury(NUM_JURY_MEMBERS, NUM_ITERS)

    # for member in members:
    #     print(f"Loaded jury member: {member.get_name()}")
    #     print(f"Initial prompt: {member.get_initial_prompt()}")

if __name__ == "__main__":
    main()