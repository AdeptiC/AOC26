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
def change_all_ranges(first, operation, second, ranges):
    new_ranges = []
    for range in ranges:
        n1 = invert(first, operation, second, range[0])
        n2 = invert(first, operation, second, range[1])
        new_ranges.append((n1, n2))
    return new_ranges

# Kollar ifall jämförelsen stämmer
def compare(number, comparison, target):
    if comparison == "<" and number < target:
        return True
    if comparison == ">" and number > target:
        return True
    return False

def correct_range_unchanged(n1, n2, comparison, target):
    if comparison == "<" and n1 >= target:
        return (n1, n2)
    if comparison == ">" and n2 <= target:
        return (n1, n2)
    if comparison == "<" and n1 < target and not n2 < target:
        n1 = target
        return (n1, n2)
    if comparison == ">" and not n1 > target and n2 > target:
        n2 = target
        return (n1, n2)
    return None

def correct_range_inverted(n1, n2, comparison, target):
    if comparison == "<" and n2 < target:
        return (n1, n2)
    if comparison == ">" and n1 > target:
        return (n1, n2)
    if comparison == "<" and n1 < target and not n2 < target:
        n2 = target - 1
        return (n1, n2)
    if comparison == ">" and not n1 > target and n2 > target:
        n1 = target + 1
        return (n1, n2)
    return None


# Detta är vid if statements så kan vi lägga till både ett nummer där vi inte körde uträkningen
# Men även ett nummer ifall att vi körde uträkningen
# Båda läggs bara till ifall att respektive jämförelse håller
def add_new_numbers(first, operation, second, comparison, target, ranges):
    new_ranges = []
    for r1_s, r1_e in ranges:
        r2_s = invert(first, operation, second, r1_s)
        r2_e = invert(first, operation, second, r1_e)

        if r2_s > r2_e:
            r2_e, r2_s = r2_s, r2_e

        new_range_unchanged = correct_range_unchanged(r1_s, r1_e, comparison, target)
        if new_range_unchanged:
            new_ranges.append(new_range_unchanged)

        new_range_inverted = correct_range_inverted(r2_s, r2_e, comparison, target)
        if new_range_inverted:
            new_ranges.append(new_range_inverted)

    return new_ranges

def combine_ranges(ranges):
    for i in range(len(ranges)):
        if ranges[i][0] > ranges[i][1]:
            ranges[i] = (ranges[i][1], ranges[i][0])
    
    new_ranges = []
    for r1, r2 in ranges:
        if len(new_ranges) == 0:
            new_ranges.append((r1, r2))
            continue

        check = False
        for i in range(len(new_ranges)):
            new_r1, new_r2 = new_ranges[i]
            if r1 == new_r2 + 1: # Rangen ligger direkt efter
                new_ranges[i] = (new_r1, r2)
                check = True
                break
            if r2 == new_r1 - 1: # Rangen ligger direkt innan
                new_ranges[i] = (r1, new_r2)
                check = True
                break
            if r1 <= new_r1 and r2 <= new_r2 and r2 >= new_r1:
                new_ranges[i] = (r1, new_r2)
                check = True
                break
            if r1 >= new_r1 and r2 >= new_r2 and r1 <= new_r2:
                new_ranges[i] = (new_r1, r2)
                check = True
                break
        if check:
            continue

        new_ranges.append((r1, r2))

    return new_ranges


ranges = [(2026, 2026)]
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
length = len(commands)
i = 1
while commands:
    print(f"Doing command {i} out of {length}")
    command = commands.pop()

    if len(command) == 3:
        ranges = change_all_ranges(*command, ranges)
    if len(command) == 5:
        ranges = add_new_numbers(*command, ranges)

    ranges = combine_ranges(ranges)
    i += 1

total = 0
for r1, r2 in ranges:
    total += r2 - r1 + 1

print(total)