def changePosition(color):
    if color == "r":
        return redDistances
    elif color == "o":
        return orangeDistances
    elif color == "y":
        return yellowDistances
    elif color == "g":
        return greenDistances
    elif color == "b":
        return blueDistances
    else:
        return violetDistances

redDistances = {"o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5, "r" : 6}
orangeDistances = {"y" : 1, "g" : 2, "b" : 3, "v" : 4, "r" : 5, "o" : 6}
yellowDistances = {"g" : 1, "b" : 2, "v" : 3, "r" : 4, "o" : 5, "y" : 6}
greenDistances = {"b" : 1, "v" : 2, "r" : 3, "o" : 4, "y" : 5, "g" : 6}
blueDistances = {"v" : 1, "r" : 2, "o" : 3, "y" : 4, "g" : 5, "b" : 6}
violetDistances = {"r" : 1, "o" : 2, "y" : 3, "g" : 4, "b" : 5, "v" : 6}

currentDict = redDistances

entireInput = "ryyrvrbobvovorobrvvobbororboyvvrbobroboborovboryroyorrooorbborboboyooovrrorovrvbrrryooooorrbrorrrybyrrvyrbborooroooryboyvvybybrbrovyrrrobbrbyybrrvrrryovrovyyvyrrborobrvrobryyrborvovrrrroorrrvryryrryyovbvyboybvoorrbybbrvrbvooyoybborbybvboooorvoyrybrbbrrbbryobrrbrrbrrrooyrrrovvrbrrrbrobrobboyrrrbrororbvrrybvoyovyvbbbrooyvbrrooboobrbrbrborrrryrvborboororryvbrrbrrrbbyobbrryoovbbbyoobbryboobrrrborbbrorvyybvborvoorobrbyrrvbyorybbvbyobboryoorrbvorvbbbyvoryorybrbroobrorryyyroorbovbybrrbrrobbbbvorovryrovbrrrrybrorbryboorvboyrvoorrrbrbvovbbvrvrororobbbrrvroooyobvooyvrbrroyrrroryvrbboyrrvorooorybbyvorrorobbrorbborrbbbbvovryvbvbvvooybbboyyrbrvyvrroobobroyoorroyroovoobborrobyroobrboroooovoobbbvrorrrovrbrybbvbyobyrbbybrbyoroyobbbrvrvyrrobyoobrorvyoroborrorroryoyboyvooobbobyvvbyrbrrbbbrroroyrorbvororrooybobroobrrbbrrorbrboobrbobbrboyvvboooryrorvrvrbrbovrrrrbvrorrooroobyoobbyboryrvryrbbrorybyoooorbrrbobbyooryborybvbybrovobroyyovvvrvoyrovryvroybrvvyroyboooybooyorrorbrobobvoyoobyryyryvoobovbyybovybovoryrorrvrorrybyybrrboo"
result = 0

r = entireInput.count("r")
o = entireInput.count("o")
y = entireInput.count("y")
g = entireInput.count("g")
b = entireInput.count("b")
v = entireInput.count("v")

newInput = "r" * r + "v" * v + "b" * b + "g" * g + "y" * y + "o" * o

for c in newInput:
    result += currentDict[c]
    currentDict = changePosition(c)

print(result)