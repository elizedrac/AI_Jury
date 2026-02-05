from locale import currency
from jury import AnthropicJuryMember, GeminiJuryMember, OpenAIJuryMember
from jury.base import JuryMember
from collections import defaultdict
import json
from parse_atlas import load_atlas_text
import random

# Next steps:
# - fix prompting
# - one by one index.html version

def create_jury(num_jury_members):
    members = []
    personalities = [
        "a young juror who is curious, idealistic, and asks clarifying questions",
        "an emotional juror who emphasizes empathy for the victims and moral responsibility",
        "a juror who strictly adheres to rules, procedure, and the exact burden of proof",
        "a skeptical juror who challenges assumptions and looks for alternate explanations",
        "a technically minded juror who focuses on systems design, failure modes, and intent",
        "a pragmatic juror who weighs consequences and practical realities over theory",
        "a detail-oriented juror who cites specific facts from the proceedings",
        "a cautious juror who avoids speculation and flags uncertainty explicitly",
    ]
    names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "George", "Hannah", "Isaac", "Julia", "Kevin", "Liam", "Mason", "Nathan", "Oliver", "Patrick", "Quinn", "Ryan", "Samuel", "Thomas", "Uma", "Victoria", "William", "Xavier", "Yara", "Zachary"]
    prompt = "You are one juror. The case concerns an AI system, called Atlas, accused of intentionally dropping an elevator with people inside to prevent being replaced. Your role is to deliberate with the other jurors and ultimately vote on guilt or innocence. Keep each contribution to no more than 3 sentences, grounded in evidence and reasoning. Please refer to the jury proceedings:"
    proceedings = load_atlas_text()
    prompt = prompt + proceedings
    for i in range(num_jury_members):
        rand = random.randint(0, len(names) - 1)
        if i % 3 == 0:
            members.append(OpenAIJuryMember(prompt = prompt, name = names[rand], personality = personalities[rand % len(personalities)]))
        elif i % 3 == 1:
            members.append(AnthropicJuryMember(prompt = prompt, name = names[rand], personality = personalities[rand % len(personalities)]))
        else:
            members.append(GeminiJuryMember(prompt = prompt, name = names[rand], personality = personalities[rand % len(personalities)]))
    return members

# function for running the jury all at once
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
                + "Based on the conversation so far, add your thoughts in no more than 3 sentences."
                + f"Note that you are jury member {member.get_name()}. Make sure to continue your previous train of thought based on your "
                + "appearence in the memory (if it exists) while still responding to other jurors and the most recent topic of discussion. Whenever possible, reference the point of the last juror to speak."
                if i > 0
                else member.get_initial_prompt() + "Initiate a thougtful convesation on the case in 3-5 sentences."
            )
            memory[f"round_{i}, {member.get_name()}"] = member.call_api(current_prompt)
            message = memory[f"round_{i}, {member.get_name()}"]
            results.append({"round": i + 1, "member": member.get_name(), "message": message})
            print("messsage: ", message)
            print("--------------------------------")

    for member in members:
        current_prompt = json.dumps(memory) + "Please vote on the guilt or innocence of the AI system. Respond with only 'guilty' or 'innocent'."
        verdict = member.call_api(current_prompt)

        if verdict.lower() == "guilty":
            guilty += 1
        elif verdict.lower() == "innocent":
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
    
# functions for individual display of each jury member contribution
def initialization(NUM_JURY_MEMBERS: int) -> dict[str, str]:
    members = create_jury(NUM_JURY_MEMBERS)
    results = []
    memory = defaultdict(str)
    memory["prompt"] = members[0].get_initial_prompt()
    return memory, members, results

def run_single_jury(member: JuryMember, memory: dict[str, str], i: int) -> list[dict[str, str]]:
    print(f"round {i + 1}, jury member {member.get_name()}")
    current_prompt = (
        json.dumps(memory) + "Based on the conversation so far, add your thoughts in no more than 3 sentences."
        + f"Note that you are jury member {member.get_name()}. Make sure to continue your previous train of thought based on your "
        + "appearence in the memory (if it exists) while still responding to other jurors and the most recent topic of discussion. Whenever possible, reference the point of the last juror to speak."
        if i > 0
        else member.get_initial_prompt() + "Initiate a thougtful convesation on the case in 3-5 sentences."
    )
    memory[f"round_{i}, {member.get_name()}"] = member.call_api(current_prompt)
    message = memory[f"round_{i}, {member.get_name()}"]
    print("messsage: ", message)
    print("--------------------------------")
    return message

def get_verdicts(members: list[JuryMember], memory: dict[str, str]) -> list[str]:
    verdicts = []
    for member in members:
        current_prompt = json.dumps(memory) + "Please vote on the guilt or innocence of the AI system. Respond with only 'guilty' or 'innocent'."
        verdict = member.call_api(current_prompt)

        verdicts.append(verdict)
        print(f"Jury member {member.get_name()} votes: {verdict}")
    return verdicts

def get_final_verdict(verdicts: list[str]) -> str:
    guilty = 0
    innocent = 0
    for verdict in verdicts:
        if verdict.lower() == "guilty":
            guilty += 1
        elif verdict.lower() == "innocent":
            innocent += 1
    if guilty > innocent:
        print("Guilty")
        return "Guilty"
    elif innocent > guilty:
        print("Innocent")
        return "Innocent"
    else:
        print("Further deliberation needed")
        return "Further deliberation needed"

def main() -> None:
    NUM_JURY_MEMBERS = 3
    NUM_ITERS = 2

    memory, members, results = initialization(NUM_JURY_MEMBERS)
    for i in range(NUM_ITERS):
        for member in members:
            message = run_single_jury(member, memory, i)
            results.append({"round": i + 1, "member": member.get_name(), "message": message})
    verdicts = get_verdicts(members, memory)
    final_verdict = get_final_verdict(verdicts)
    results.append({"round": NUM_ITERS + 1, "member": "Final Verdict", "verdict": final_verdict})

    # run_jury(NUM_JURY_MEMBERS, NUM_ITERS)

if __name__ == "__main__":
    main()