data = "o??v???y"

for i in range(1,len(data)):
    program = data[0:i]
    print(f"Checking {program}")
    for j in range(i, len(data), i):
        new_program = list(program)
        compare = data[j:j+i]
        matches_rule = True
        print("comparing", program, compare)
        for (k, (l,r)) in enumerate(zip(program, compare)):
            if (l != '?' and r == '?') or l == r:
                new_program[k] = l
            elif l == '?' and r != '?':
                new_program[k] = r
            else:
                # print("No match")
                matches_rule = False
        if not matches_rule:
            print("Exit")
            break
    program = ''.join(new_program)
    print("Now: ", program, matches_rule)
