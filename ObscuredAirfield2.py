listofnum = set()
graph = {}

# Läser först in hela grafen
with open("ObscuredAirfieldInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        split = line.strip().split("-")

        mainNum = int(split[0])
        others = list(map(int, split[1].split(",")))

        if mainNum not in listofnum:
            listofnum.add(mainNum)
            graph[mainNum] = [ set(), None, 0 ]

        for num in others:
            if num not in listofnum:
                listofnum.add(num)
                graph[num] = [ set(), None, 0 ]

            graph[mainNum][0].add(num)
            graph[num][0].add(mainNum)

# Kör 3st bfs för att få avståndet till dom 3 punkterna som vi vet
node1bfs = {1 : 0}
node2bfs = {2 : 0}
node3bfs = {3 : 0}

queue = [ 1 ]
graph[1][2] += 1

while queue:
    curNode = queue.pop(0)

    for neighbor in graph[curNode][0]:
        if graph[neighbor][2] == 0:
            queue.append(neighbor)
            node1bfs[neighbor] = node1bfs[curNode] + 1
            graph[neighbor][2] += 1

queue = [ 2 ]
graph[2][2] += 1

while queue:
    curNode = queue.pop(0)

    for neighbor in graph[curNode][0]:
        if graph[neighbor][2] == 1:
            queue.append(neighbor)
            node2bfs[neighbor] = node2bfs[curNode] + 1
            graph[neighbor][2] += 1

queue = [ 3 ]
graph[3][2] += 1

while queue:
    curNode = queue.pop(0)

    for neighbor in graph[curNode][0]:
        if graph[neighbor][2] == 2:
            queue.append(neighbor)
            node3bfs[neighbor] = node3bfs[curNode] + 1
            graph[neighbor][2] += 1

# Våra punkter och avstånd
x1, y1, d1 = 47, 30, node1bfs[2026]
x2, y2, d2 = 29, 59, node2bfs[2026]
x3, y3, d3 = 56, 35, node3bfs[2026]

def dist(x, y):
    if abs(x1 - x) + abs(y1 - y) != d1:
        return False
    if abs(x2 - x) + abs(y2 - y) != d2:
        return False
    if abs(x3 - x) + abs(y3 - y) != d3:
        return False
    return True

for x in range(-100, 100):
    for y in range(-100, 100):
        if dist(x, y):
            print(x, y)

# Fick 6st svar, det rätta var (45,38)