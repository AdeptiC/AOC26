# roygbv

finalInstructions = 0

with open("PerilousPierInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        text = line.strip()
        length = len(line)

        for result in range(1, length):
            success = True

            positions = [ "?" for i in range(result) ]

            for i, char in enumerate(text):
                if char != "?":
                    position = i % result
                    if positions[position] != "?" and positions[position] != char:
                        success = False
                        break
                    else:
                        positions[position] = char

            if success:
                finalInstructions += result
                break

print(finalInstructions)