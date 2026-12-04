IDs = [ [i, 0] for i in range(1000) ]

with open("DustyShedInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        IDs[int(line.strip())][1] += 1

newIDs = [ IDs[i] for i in range(1000) if IDs[i][1] != 0 ]

newIDs.sort(key= lambda x: x[1], reverse=False)

print(newIDs[0][0] * newIDs[1][0] * newIDs[2][0])