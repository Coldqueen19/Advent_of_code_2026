data = open("day4data.txt").readlines()

acc = 0


def solve(data):
    for i in range(1,len(data)):
        program = data[0:i]
        for j in range(i, len(data), i):
            new_program = list(program)
            compare = data[j:j+i]
            matches_rule = True
            for (k, (l,r)) in enumerate(zip(program, compare)):
                if (l != '?' and r == '?') or l == r:
                    new_program[k] = l
                elif l == '?' and r != '?':
                    new_program[k] = r
                else:
                    # print("No match")
                    matches_rule = False
            if not matches_rule:
                break
            program = ''.join(new_program)
        if matches_rule:
            return len(program)
    return len(line)

print("SOlve", solve("r???"))

for line in data:
    print(line.strip())
    acc += solve(line.strip())

print(acc)
