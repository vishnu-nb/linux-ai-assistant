import subprocess


ALLOWED_COMMANDS = {

    "ram": [
        "free",
        "-h"
    ],

    "cpu": [
        "lscpu"
    ]

}


def execute_tool(tool_name):

    if tool_name not in ALLOWED_COMMANDS:
        return "Tool not allowed"


    command = ALLOWED_COMMANDS[tool_name]


    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )


    return result.stdout



if __name__ == "__main__":

    print("RAM:")
    print(execute_tool("ram"))


    print("CPU:")
    print(execute_tool("cpu"))
