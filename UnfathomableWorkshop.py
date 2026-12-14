stages = 0

cur_room = ""

mundane_rooms = {}
recursive_rooms = {}
temp_lines = []

with open("UnfathomableWorkshopInputExempel.txt", "r", encoding="utf-8") as file:
    for line in file:
        if not line.strip():
            if stages == 1:
                recursive_rooms[cur_room] = temp_lines
                temp_lines = []
            if stages == 2:
                mundane_rooms[cur_room] = temp_lines
                temp_lines = []

            stages = (stages + 1) % 3
            continue

        if stages == 0:
            cur_room = line.strip()
            stages = (stages + 1) % 3
            continue

        if stages == 1:
            temp_lines.append(line.strip())

        if stages == 2:
            temp_lines.append(line.strip())

print("Mundane Rooms")
for key, item in mundane_rooms.items():
    print(key, item)

print()
print("Recursive Rooms")
for key, item in recursive_rooms.items():
    print(key, item)



# Okej vi har läst in alla orginella rummen
# Nu ska jag försöka att istället

def bfs(graph, key):
    answers = {"UU" : float('inf'),
                "DD" : float('inf'),
                "LL" : float('inf'),
                "RR" : float('inf')}

    temp = {"U" : (0, int(len(graph[0]) / 2)),
            "D" : (len(graph) - 1, int(len(graph[0]) / 2)),
            "L" : (int(len(graph) / 2), 0),
            "R" : (int(len(graph) / 2), len(graph[0]) - 1)}

    d_temp = {"U" : (-1, 0),
              "D" : (1, 0),
              "L" : (0, -1),
              "R" : (0, 1)}

    for dir in ["U", "D", "L", "R"]:
        sx, sy = temp[dir]
        visited = [ [ False for i in range(len(graph[0])) ] for j in range(len(graph))]
        visited[sx][sy] = True
        
        queue = []
        queue.append((sx, sy, 0))

        while queue:
            cur_x, cur_y, depth = queue.pop(0)

            for key, val in temp.items():
                combined = str(dir) + str(key)
                if combined not in answers and val == (cur_x, cur_y):
                    answers[combined] = depth

            for dx, dy in d_temp.values():
                if cur_x + dx >= 0 and cur_x + dx <= len(graph) - 1 and cur_y + dy >= 0 and cur_y + dy <= len(graph[0]) - 1:
                    if not visited[cur_x + dx][cur_y + dy] and graph[cur_x + dx][cur_y + dy] == ".":
                        visited[cur_x + dx][cur_y + dy] = True
                        queue.append((cur_x + dx, cur_y + dy, depth + 1))

    return answers

room_directions = {}
for key, rows in mundane_rooms.items():
    graph = []
    for row in rows:
        graph.append(row)

    test = bfs(graph, key)
    room_directions[key] = test

for key, val in room_directions.items():
    print(key, val)

# Okej så nu har vi hur alla olika rum kan gå up/ner/vänster/höger osv
# Så nu borde vi kunna räkna ut hur långt det är för de hela större rummen

# Okej så problemen som jag har stött på:

#  Det sista rummet som jag har kommer bli 6 131 066 257 801 x 6 131 066 257 801 stort. Även 
#  om jag tar bort det sista mundane steget så är det 322 687 697 779 x 322 687 697 779 som
#  fortfarande är alderless för stort.
# 
#  Detta betyder att det måste finnas något sätt att liksom ta med information upp så att du kan
#  lösa de recursiva rummen med hjälp av de rummen som är i dom.
#  Problemet blir att jag vet inte hur jag ska göra om det är typ Djikstras för man måste
#  ju spara alla kant-noderna till varanda som avstånd vilket känns väldigt jobbigt/ mycket. Men
#  kanske att det är nog för då i slutet så får du att du vet alla kant-noder till varandra och
#  kan då endast ta kortaste vänstra till högra noden? Kanske är något sånt.
#  
#  Annars kanske det finns något smart sätt att se symmetri/ upprepningar i hur rummen placeras
#  som gör så att man slipper att titta på det stora rummet. Men har inte hittat det ännu isåfall.