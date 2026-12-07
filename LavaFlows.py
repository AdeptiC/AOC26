fullNodeInformation = {}

with open("LavaFlowsInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.strip().__contains__("is at"):
            node, coordinates = line.strip().split("is at")
            x, y = map(int, coordinates.split(","))
            node = node.strip()

            fullNodeInformation[node] = ("is at", x, y)
        elif line.strip().__contains__("from"):
            node, rest = line.strip().split("is")
            node = node.strip()

            coordinates, node2 = rest.strip().split("from")
            dx, dy = map(int, coordinates.split(","))
            node2 = node2.strip()
            fullNodeInformation[node] = ("from", dx, dy, node2)
        else:
            # FNK is between CWSMJ and WGRTF
            node, rest = line.strip().split("is between")
            node1, node2 = rest.strip().split("and")
            node = node.strip()
            node1 = node1.strip()
            node2 = node2.strip()
            fullNodeInformation[node] = ("between", node1, node2)

def getPosition(node):
    if fullNodeInformation[node][0] == "is at":
        return fullNodeInformation[node][1], fullNodeInformation[node][2]
    elif fullNodeInformation[node][0] == "from":
        dx, dy = fullNodeInformation[node][1], fullNodeInformation[node][2]
        x, y = getPosition(fullNodeInformation[node][3])

        return x + dx, y + dy
    else:
        x1, y1 = getPosition(fullNodeInformation[node][1])
        x2, y2 = getPosition(fullNodeInformation[node][2])

        return int((x1 + x2) / 2), int((y1 + y2) / 2)

x, y = getPosition("SHOVEL")
print(x, y)