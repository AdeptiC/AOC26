# Börjar med att dela upp alla små rader utav grids i en lista.
# Alla små grids får varsin matrix i den inre listan.
row_grids = []

with open("IcyExpanseInput.txt", "r", encoding="utf-8") as file:
    flag = False
    matrix = []
    for line in file:
        if not line.strip():
            continue

        line = line.strip()
        matrix.append(list(map(str, line)))

        if all(c == "#" for c in line):
            if not flag:
                flag = True
            else: # Här har jag slutet på raden dvs vi sparar alla grids
                flag = False
                small_grids = []
                last_match = 0

                for i in range(1, len(matrix[0])):
                    check = True
                    for j in range(len(matrix)):
                        if matrix[j][i] != "#":
                            check = False
                            break
                    if check: # Hittar där jag ska spara det mindre griddet
                        new_matrix = []
                        for row in matrix:
                            new_row = []
                            for k in range(last_match, i+1):
                                new_row.append(row[k])
                            new_matrix.append(new_row)
                        small_grids.append(new_matrix)
                        last_match = i

                row_grids.append(small_grids)
                matrix = []

# Printar så allt funkar
for i, small_grids in enumerate(row_grids, 1):
    print(f"Row {i}")
    for j, grid in enumerate(small_grids, 1):
        print(f"Small Grid {j}")
        for row in grid:
            for c in row:
                print(c, end='')
            print()
        print()

def bfs_step(i, j, visited, queue, depth, grid):
    if (i-1, j) not in visited and grid[i][j] != "#":
        queue.append((i-1, j, depth+1))
        visited.add((i-1, j))
    if (i+1, j) not in visited and grid[i][j] != "#":
        queue.append((i+1, j, depth+1))
        visited.add((i+1, j))
    if (i, j-1) not in visited and grid[i][j] != "#":
        queue.append((i, j-1, depth+1))
        visited.add((i, j-1))
    if (i, j+1) not in visited and grid[i][j] != "#":
        queue.append((i, j+1, depth+1))
        visited.add((i, j+1))
    return visited, queue

# Kör BFS för alla
all_solutions = []
for small_grids in row_grids:
    result = 0

    for grid in small_grids:
        starting_i = None
        starting_j = None

        for i, row in enumerate(grid):
            for j, node in enumerate(row):
                if node == "@":
                    starting_i = i
                    starting_j = j

        queue = [(starting_i, starting_j, 0)]
        visited = set((starting_i, starting_j))

        while queue:
            i, j, depth = queue.pop(0)

            if grid[i][j] == "S":
                result += depth
                break

            bfs_step(i, j, visited, queue, depth, grid)

    all_solutions.append(result)

print(all_solutions)
result = 1
for sol in all_solutions:
    result *= sol
print(result)