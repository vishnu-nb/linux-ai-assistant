from tools import execute_tool
from parser import parse_cpu, parse_ram


ram = execute_tool("ram")

cpu = execute_tool("cpu")


print("RAM JSON")
print(parse_ram(ram))


print("\nCPU JSON")
print(parse_cpu(cpu))
