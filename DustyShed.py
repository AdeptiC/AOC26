IDs = [ [i, 0] for i in range(1000) ]

with open("DustyShedInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        IDs[int(line.strip())][1] += 1

IDs.sort(key= lambda x: x[1], reverse=True)

print(IDs[0][0] * IDs[1][0] * IDs[2][0])