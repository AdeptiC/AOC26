def applyOperation(op, currentNumber, currentString):
    if op == "[oct]":
        if len(f"{currentNumber:o}") > 4:
            return currentNumber, currentString
        return int(f"{currentNumber:o}"), f"{currentNumber:o}"
    elif op == "[1->9]":
        return int(currentString.replace("1", "9")), currentString.replace("1", "9")
    elif op == "[*9]":
        if len(str(currentNumber * 9)) > 4:
            return currentNumber, currentString
        return currentNumber * 9, str(currentNumber * 9)
    elif op == "[*5]":
        if len(str(currentNumber * 5)) > 4:
            return currentNumber, currentString
        return currentNumber * 5, str(currentNumber * 5)
    elif op == "[/3]":
        return int(currentNumber / 3), str(int(currentNumber / 3))
    elif op == "[6]":
        if len(currentString) == 4:
            return currentNumber, currentString
        if currentNumber == 0:
            return 6, "6"
        else:
            return int(currentString + "6"), currentString + "6"
    elif op == "[bksp]":
        if len(currentString) == 1:
            return 0, "0"
        else:
            return int(currentString[:-1]), currentString[:-1]
    elif op == "[9]":
        if len(currentString) == 4:
            return currentNumber, currentString
        if currentNumber == 0:
            return 9, "9"
        else:
            return int(currentString + "9"), currentString + "9"
    else: # [0->2]
        return int(currentString.replace("0", "2", 3)), currentString.replace("0", "2", 3)

operations = [ "[oct]", "[1->9]", "[*9]", "[*5]", "[/3]", "[6]", "[bksp]", "[9]", "[0->2]" ]

reachableNumbers = set()

queue = [0]
reachableNumbers.add(0)

while queue:
    num = queue.pop(0)
    numString = str(num)

    for op in operations:
        newNum, newString = applyOperation(op, num, numString)
        if newNum not in reachableNumbers:
            reachableNumbers.add(newNum)
            queue.append(newNum)

result = 0

for num in reachableNumbers:
    result += num

print(result)