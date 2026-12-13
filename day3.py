data = open("day3Data.txt").readlines()

map = {}
no_x = 0
no_y = 0

for (y, line) in enumerate(data):
    line = line.strip()
    for (x,c) in enumerate(line):
        map[(x,y)] = c
    no_y += 1

no_x = len(map) // no_y

squares = 0

for x in range(no_x):
    for y in range(no_y):
        if map[(x,y)] == '#':
            for i in range(y+1,no_y):
                if map[(x,i)]  == '#':
                    size = i-y
                    if map.get((x+size,y),'.') == '#' and map.get((x,y+size),'.') == '#' and map.get((x+size,y+size),'.') == '#':
                        squares += 1


print(squares)