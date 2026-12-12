def parse_cpu(cpu_output):

    data = {}

    lines = cpu_output.split("\n")

    for line in lines:

        if "Model name" in line:
            data["processor"] = line.split(":")[1].strip()

        if line.startswith("CPU(s):"):
       	    data["cores"] = line.split(":")[1].strip()

    return data



def parse_ram(ram_output):

    data = {}

    lines = ram_output.split("\n")

    for line in lines:

        if "Mem:" in line:

            parts = line.split()

            data["total_memory"] = parts[1]
            data["used_memory"] = parts[2]
            data["available_memory"] = parts[6]


    return data
