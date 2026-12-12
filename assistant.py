import ollama

from ai_tools import TOOLS


client = ollama.Client(
    host="http://172.21.0.1:11434"
)


def ask_llm(prompt):

    response = client.chat(
        model="phi3:mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]



def choose_tool(question):

    question = question.lower()

    if "ram" in question or "memory" in question:
        return "get_ram"

    if "cpu" in question or "processor" in question:
        return "get_cpu"

    return "none"



def run_assistant(question):

    tool = choose_tool(question)


    if tool == "get_ram":

        data = TOOLS["get_ram"]()

        prompt = f"""
You are a Linux hardware assistant.

Explain this RAM information to the user in a simple way.

RAM data:
{data}

Do not say you cannot access hardware.
The data is already collected from the user's system.
"""

        return ask_llm(prompt)



    elif tool == "get_cpu":

        data = TOOLS["get_cpu"]()

        prompt = f"""
You are a Linux hardware assistant.

Explain this CPU information to the user in a simple way.

CPU data:
{data}

Do not say you cannot access hardware.
The data is already collected from the user's system.
"""

        return ask_llm(prompt)



    else:

        return ask_llm(question)



if __name__ == "__main__":

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        answer = run_assistant(question)

        print("\nAssistant:", answer)
