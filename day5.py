

def possibilities(starting_screen: int) -> list[int]:
    possibilites = []
    number = starting_screen * 10 + 9
    possibilites.append(number)
    number = starting_screen * 9
    possibilites.append(number)
    number = starting_screen // 2
    possibilites.append(number)
    number = str(starting_screen)
    number = number.replace("1", "9")
    number = int(number)
    possibilites.append(number)
    number = starting_screen // 10
    possibilites.append(number)
    number = oct(starting_screen)
    number = number[2:]
    number = int(number)
    possibilites.append(number)
    return possibilites

results = set(possibilities(0))
while True:
    results2 = set()

    for item in results:
        values2 = possibilities(item)
        for thing in values2:
            results2.add(thing)

    results3 = results2.copy()
    for item in results2:
        if item > 9999:
            results3.remove(item)

    if results3.issubset(results):
        break

    results.update(results3)


accumulator = 0

for item in results:
    accumulator += item

print(f"Part 2: {accumulator}")
