from tools import execute_tool
from parser import parse_ram, parse_cpu


def get_ram():

    output = execute_tool("ram")

    return parse_ram(output)



def get_cpu():

    output = execute_tool("cpu")

    return parse_cpu(output)



TOOLS = {

    "get_ram": get_ram,

    "get_cpu": get_cpu

}
