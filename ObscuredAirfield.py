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
            graph[mainNum] = [ set(), None ]

        for num in others:
            if num not in listofnum:
                listofnum.add(num)
                graph[num] = [ set(), None ]

            graph[mainNum][0].add(num)
            graph[num][0].add(mainNum)

# Tar alla som är längst ut
for node in graph.values():
    if len(node[0]) <= 3:
        node[1] = 1

# Sedan kan vi gå in en level i taget tills vi är klara
change = True
lastLevel = 1

while change:
    change = False

    for node in graph.values():
        for neighbor in node[0]:
            if graph[neighbor][1] == lastLevel and node[1] == None:
                node[1] = lastLevel + 1
                change = True

    lastLevel += 1

# Mitten noden har högst level
middleLamp = None
highestLevel = 0

for key, value in graph.items():
    if value[1] > highestLevel:
        highestLevel = value[1]
        middleLamp = key

print(middleLamp)
print(highestLevel)