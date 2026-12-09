matrix = []

with open("PeacefulParlorInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        matrix.append(list(map(str, line.strip())))

success = True
while success:
    success = False

    for i, row in enumerate(matrix):
        for j, node in enumerate(row):
            if node == "&":
                continue
            up = matrix[i-1][j]
            down = matrix[i+1][j]
            left = matrix[i][j-1]
            right = matrix[i][j+1]

            if node == ".":
                if (up == "&" or up == "#" or up == "J" or up == "L" or up == "-") and (
                    left == "&" or left == "#" or left == "7" or left == "J" or left == "|") and (
                    right == "." or right == "7" or right == "J" or right == "-") and (
                    down == "." or down == "L" or down == "J" or down == "|"): # Måste vara F
                    matrix[i][j] = "F"
                    success = True
                elif (up != "7" and up != "F" and up != "|") and (
                    left != "F" and left != "L" and left != "-") and (
                    right == "J" or right == "7" or right == "-") and (
                    down == "J" or down == "L" or down == "|"): # Måste vara F
                    matrix[i][j] = "F"
                    success = True
                elif (up == "&" or up == "#" or up == "J" or up == "L" or up == "-") and (
                    right == "&" or right == "#" or right == "F" or right == "L" or right == "|") and (
                    left == "." or left == "F" or left == "L" or left == "-") and (
                    down == "." or down == "L" or down == "J" or down == "|"): # Måste vara 7
                    matrix[i][j] = "7"
                    success = True
                elif (up != "7" and up != "F" and up != "|") and (
                    right != "J" and right != "7" and right != "-") and (
                    left == "F" or left == "L" or left == "-") and (
                    down == "J" or down == "L" or down == "|"): # Måste vara 7
                    matrix[i][j] = "7"
                    success = True
                elif (left == "&" or left == "#" or left == "J" or left == "7" or left == "|") and (
                    down == "&" or down == "#" or down == "F" or down == "7" or down == "-") and (
                    up == "." or up == "F" or up == "7" or up == "|") and (
                    right == "." or right == "J" or right == "7" or right == "-"): # Måste vara L
                    matrix[i][j] = "L"
                    success = True
                elif (down != "J" and down != "L" and down != "|") and (
                    left != "F" and left != "L" and left != "-") and (
                    up == "F" or up == "7" or up == "|") and (
                    right == "J" or right == "7" or right == "-"): # Måste vara L
                    matrix[i][j] = "L"
                    success = True
                elif (down == "&" or down == "#" or down == "F" or down == "7" or down == "-") and (
                    right == "&" or right == "#" or right == "L" or right == "F" or right == "|") and (
                    left == "." or left == "F" or left == "L" or left == "-") and (
                    up == "." or up == "F" or up == "7" or up == "|"): # Måste vara J
                    matrix[i][j] = "J"
                    success = True
                elif (down != "J" and down != "L" and down != "|") and (
                    right != "J" and right != "7" and right != "-") and (
                    up == "F" or up == "7" or up == "|") and (
                    left == "F" or left == "L" or left == "-"): # Måste vara J
                    matrix[i][j] = "J"
                    success = True
                elif (up == "&" or up == "#" or up == "J" or up == "L" or up == "-") and (
                    down == "&" or down == "#" or down == "F" or down == "7" or down == "-") and (
                    left == "." or left == "F" or left == "L" or left == "-") and (
                    right == "." or right == "J" or right == "7" or right == "-"): # Måste vara -
                    matrix[i][j] = "-"
                    success = True
                elif ((up != "7" and up != "F" and up != "|")) and (
                    down != "L" and down != "J" and down != "|") and (
                    left == "F" or left == "L" or left == "-") and (
                    right == "J" or right == "7" or right == "-"): # Måste vara -
                    matrix[i][j] = "-"
                    success = True
                elif (left == "&" or left == "#" or left == "J" or left == "7" or left == "|") and (
                    right == "&" or right == "#" or right == "L" or right == "F" or right == "|") and (
                    up == "." or up == "F" or up == "7" or up == "|") and (
                    down == "." or down == "L" or down == "J" or down == "|"): # Måste vara |
                    matrix[i][j] = "|"
                    success = True
                elif (left != "F" and left != "L" and left != "-") and (
                    right != "J" and right != "7" and right != "-") and (
                    up == "F" or up == "7" or up == "|") and (
                    down == "J" or down == "L" or down == "|"): # Måste vara |
                    matrix[i][j] = "|"
                    success = True

total = 0

for i, row in enumerate(matrix):
    for j, node in enumerate(row):
        if node == "|":
            total += 2 * (1 + i - 1 + 1000 * (j - 1))
        elif node == "-":
            total += 3 * (1 + i - 1 + 1000 * (j - 1))
        elif node == "F":
            total += 5 * (1 + i - 1 + 1000 * (j - 1))
        elif node == "7":
            total += 7 * (1 + i - 1 + 1000 * (j - 1))
        elif node == "L":
            total += 11 * (1 + i - 1 + 1000 * (j - 1))
        elif node == "J":
            total += 13 * (1 + i - 1 + 1000 * (j - 1))

print(total)