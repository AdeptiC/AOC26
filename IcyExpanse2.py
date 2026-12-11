import heapq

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

# BFS för vår heuristic
def bfs_step(i, j, visited, queue, depth, grid):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for di, dj in directions:
        if grid[i+di][j+dj] != "#" and (i+di, j+dj) not in visited:
            visited.add((i+di, j+dj))
            queue.append((i+di, j+dj, depth + 1))

    return visited, queue

# Vi kör BFS ifrån S för heuristic. Euclidean hade funkat med men hade ju redan DFS koden
def generate_heuristic(grids):
    heuristics = []
    for grid in grids:
        heuristic = []
        starting_i = None
        starting_j = None
        for i, row in enumerate(grid):
            h_row = []
            for j, c in enumerate(row):
                if c == "S":
                    starting_i = i
                    starting_j = j
                h_row.append(float('inf'))
            heuristic.append(h_row)

        visited = set((starting_i, starting_j))
        queue = [(starting_i, starting_j, 0)]

        while queue:
            cur_i, cur_j, depth = queue.pop(0)
            heuristic[cur_i][cur_j] = depth

            visited, queue = bfs_step(cur_i, cur_j, visited, queue, depth, grid)

        heuristics.append(heuristic)

    return heuristics

# För heuristic så tar vi max utav alla våra states och hanterar bara ett värde
def get_heuristic(state, heuristics):
    h = 0
    for i, heuristic in enumerate(heuristics):
        row, col = state[i]
        h = max(h, heuristic[row][col])
    return h

# Vår a* loop funktion
def a_star_step(state, heuristics, heap, grids, depth):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # Testar alla directions och sparar vilken state varje grid hade hamnat på
    for di, dj in directions:
        new_state = []
        for k, grid in enumerate(small_grids):
            i, j = state[k]
            if grid[i+di][j+dj] != "#":
                new_state.append((i+di, j+dj))
            else:
                new_state.append((i, j))
        new_state = tuple(new_state)

        # Pushar in de nya värdena i vår heap
        heapq.heappush(heap, (get_heuristic(new_state, heuristics) + depth + 1, new_state, depth + 1, get_heuristic(new_state, heuristics)))

    return heap


# BFS var för sölig, så jag byter till A* och använder en Heap istället
all_solutions = []
for small_grids in row_grids:
    result = 0
    state = []

    # Tar ut alla våra start-positioner (är alltid 1, 1 men ändå)
    for grid in small_grids:
        for i, row in enumerate(grid):
            for j, c in enumerate(row):
                if grid[i][j] == "@":
                    state.append((i, j))
    state = tuple(state) # Detta är bara för att heap ska kunna sortera, funkar inte med dict

    best_state = {}
    heuristic = generate_heuristic(small_grids)
    heap = []
    heapq.heapify(heap)
    heapq.heappush(heap, (get_heuristic(state, heuristic) + 0, state, 0, get_heuristic(state, heuristic)))

    while heap:
        # Man kan nog göra detta snyggare, känns så onödigt att lagra allt 2 gånger
        # Kollar om vi kan strunta i nuvarande lösningen, dvs om vi kommer tillbaka till en punkt
        # som vi redan har varit så kan vi kolla om dens total är bättre än föregående
        total, state, depth, h = heapq.heappop(heap)
        if state in best_state:
            if total >= best_state[state]:
                continue
        best_state[state] = total

        # Kolla om vi har lösningen
        check = True
        for k, grid in enumerate(small_grids):
            i, j = state[k]
            if grid[i][j] != "S":
                check = False
                break
        if check:
            all_solutions.append(depth)
            break

        heap = a_star_step(state, heuristic, heap, small_grids, depth)

print(all_solutions)
result = 1
for sol in all_solutions:
    result *= sol
print(result)