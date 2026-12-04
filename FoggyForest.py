def checkSquare(row, col, size):
    if row + size >= rows or col + size >= cols:
        return False
    if matrix[row][col] == "#" and matrix[row + size][col] == "#" and matrix[row][col + size] == "#" and matrix[row + size][col + size] == "#":
        return True
    else:
        return False

matrix = []

with open("FoggyForestInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        matrix.append(line.strip())

rows = len(matrix)
cols = len(matrix[0])

result = 0

for size in range(1, min(rows, cols)):
    for row in range(len(matrix)):
        for col in range(len(matrix[0])):
            if checkSquare(row, col, size):
                result += 1

print(result)