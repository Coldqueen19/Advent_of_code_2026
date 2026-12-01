data_list = {}

data = open("day1Data.txt")

for item in data:
    item = item.strip('\n')
    item = int(item)
    if item not in data_list:
        data_list[item] = 1
    else:
        data_list[item] += 1


top_keys = []

for i in range(3):
    highest_value = 0
    most_common_key = 0
    for key, value in data_list.items():
        if value > highest_value:
            highest_value = value
            most_common_key = key
    top_keys.append(most_common_key)
    del data_list[most_common_key]

print(f"Part 1: {top_keys[0]*top_keys[1]*top_keys[2]}")

bottom_keys = []

for i in range(3):
    lowest_value = 10000000000000000
    least_common_key = 0
    for key, value in data_list.items():
        if value < lowest_value:
            lowest_value = value
            least_common_key = key
    bottom_keys.append(least_common_key)
    del data_list[least_common_key]

print(f"Part 2: {bottom_keys[0]*bottom_keys[1]*bottom_keys[2]}")