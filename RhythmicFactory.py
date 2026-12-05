def applyOperation(op):
    if op == "[oct]":
        return int(f"{currentNumber:o}"), f"{currentNumber:o}"
    elif op == "[1->9]":
        return int(currentString.replace("1", "9")), currentString.replace("1", "9")
    elif op == "[*9]":
        return currentNumber * 9, str(currentNumber * 9)
    elif op == "[*5]":
        return currentNumber * 5, str(currentNumber * 5)
    elif op == "[/3]":
        return int(currentNumber / 3), str(int(currentNumber / 3))
    elif op == "[6]":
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
        if currentNumber == 0:
            return 9, "9"
        else:
            return int(currentString + "9"), currentString + "9"
    else: # [0->2]
        return int(currentString.replace("0", "2", 3)), currentString.replace("0", "2", 3)

operations = [ "[oct]", "[1->9]", "[*9]", "[*5]", "[/3]", "[6]", "[bksp]", "[9]", "[0->2]" ]

currentNumber = 0
currentString = "0"

reachableNumbers = set()

for op1 in operations:
    for op2 in operations:
        for op3 in operations:
            currentNumber = 0
            currentString = "0"

            currentNumber, currentString = applyOperation(op1)
            currentNumber, currentString = applyOperation(op2)
            currentNumber, currentString = applyOperation(op3)

            reachableNumbers.add(currentNumber)

result = 0

for num in reachableNumbers:
    result += num

print(result)