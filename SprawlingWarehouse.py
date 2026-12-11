def add_acc(first, operation, second, acc):
    if operation == "-":
        if first == "acc":
            acc = acc - second
        else:
            acc = first - acc
    else:
        if first == "acc":
            acc = acc + second
        else:
            acc = first + acc

    return acc

def run_command(first, operation, second, acc, comparison = None, target = None, comp = False):
    if comp:
        if comparison == "<" and acc < target:
            return add_acc(first, operation, second, acc)
        elif comparison == ">" and acc > target:
            return add_acc(first, operation, second, acc)
        return acc
    else:
        return add_acc(first, operation, second, acc)

acc = 2026

with open("SprawlingWarehouseInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.__contains__("if"):
            _, _, first, operation, second, _, _, comparison, target = line.split()
            if first != "acc":
                first = int(first)
            if second != "acc":
                second = int(second)
            target = int(target)
            acc = run_command(first, operation, second, acc, comparison, target, True)
        else:
            _, _, first, operation, second = line.split()
            if first != "acc":
                first = int(first)
            if second != "acc":
                second = int(second)
            acc = run_command(first, operation, second, acc)

print(acc)