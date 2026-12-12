from fastapi import FastAPI

from tools import execute_tool
from parser import parse_cpu, parse_ram


app = FastAPI(
    title="Linux Hardware AI Assistant"
)


@app.get("/")
def home():

    return {
        "message": "AI Hardware Assistant Running"
    }



@app.get("/hardware/ram")
def hardware_ram():

    output = execute_tool("ram")

    result = parse_ram(output)

    return result



@app.get("/hardware/cpu")
def hardware_cpu():

    output = execute_tool("cpu")

    result = parse_cpu(output)

    return result
