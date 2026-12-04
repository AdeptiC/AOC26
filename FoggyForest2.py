def checkSquare(row, col, size):
    count = 0
    if row + size >= rows or col + size >= cols:
        return count
    for offset in range(size):
        if matrix[row][col + offset] == "#" and matrix[row + size - offset][col] == "#" and matrix[row + offset][col + size] == "#" and matrix[row + size][col + size - offset] == "#":
            count += 1

    return count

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
            result += checkSquare(row, col, size)

print(result)