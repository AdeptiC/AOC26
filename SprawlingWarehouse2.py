# Gör motsatsen dvs säg acc + X = value -> acc = value - X osv
def invert(first, operation, second, value):
    if first == "acc" and operation == "+":
        return value - second
    if first == "acc" and operation == "-":
        return value + second
    if second == "acc" and operation == "+":
        return value - first
    if second == "acc" and operation == "-":
        return first - value

# Loopar bara och ändrar alla tal
def change_all_numbers(first, operation, second, numbers):
    new_numbers = []
    for number in numbers:
        new_numbers.append(invert(first, operation, second, number))
    return new_numbers

# Kollar ifall jämförelsen stämmer
def compare(number, comparison, target):
    if comparison == "<" and number < target:
        return True
    if comparison == ">" and number > target:
        return True
    return False

# Detta är vid if statements så kan vi lägga till både ett nummer där vi inte körde uträkningen
# Men även ett nummer ifall att vi körde uträkningen
# Båda läggs bara till ifall att respektive jämförelse håller
def add_new_numbers(first, operation, second, comparison, target, numbers):
    new_numbers = []
    for number in numbers:
        n1 = number
        n2 = invert(first, operation, second, number)

        if not compare(n1, comparison, target):
            new_numbers.append(n1)
        if compare(n2, comparison, target):
            new_numbers.append(n2)

    return new_numbers

numbers = [2026]
commands = []

# Läser in och sparar alla commands istället 
with open("SprawlingWarehouseInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.__contains__("if"):
            _, _, first, operation, second, _, _, comparison, target = line.split()
            if first != "acc":
                first = int(first)
            if second != "acc":
                second = int(second)
            target = int(target)
            commands.append((first, operation, second, comparison, target))
        else:
            _, _, first, operation, second = line.split()
            if first != "acc":
                first = int(first)
            if second != "acc":
                second = int(second)

            commands.append((first, operation, second))

# Loopar igenom alla
i = 1
count = 0
length = len(commands)
while commands:
    print(f"Commando {i} utav {length}")
    command = commands.pop()

    if len(command) == 3:
        numbers = change_all_numbers(*command, numbers)
    if len(command) == 5:
        count += 1
        numbers = add_new_numbers(*command, numbers)

    i += 1

    if count == 10:
        break

numbers.sort()
print(numbers)
print(f"Count - {count}")
print(f"Length {len(numbers)}")