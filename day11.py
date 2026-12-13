data = open("day11data.txt").readlines()

instruction = ""

acc = 238

for line in data:
    line = line[6:]
    line = line.strip("\n")
    if "if" in line:
        line = line + " else acc"
    acc = eval(line)

print(f"Part 1: {acc}")