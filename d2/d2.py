with open('d2input.txt') as file:
    lines = file.read().splitlines()

def ToNum(char):
    if char == "r":
        return 1
    elif char == "o":
        return 2
    elif char == "y":
        return 3
    elif char == "g":
        return 4
    elif char == "b":
        return 5
    elif char == "v":
        return 6

distance = 0
currNum = 1
for char in lines[0][0:]:
    nextNum = ToNum(char)
    if currNum < nextNum:
        distance += (nextNum - currNum)
        currNum = nextNum
    elif currNum == nextNum:
        distance += 6
        currNum = nextNum
    else:
        distance += (6 - currNum + nextNum)
        currNum = nextNum
print(distance)



newLine = ""
for i in range(lines[0].count("r")):
    newLine += "r"
for i in range(lines[0].count("v")):
    newLine += "v"
for i in range(lines[0].count("b")):
    newLine += "b"
for i in range(lines[0].count("g")):
    newLine += "g"
for i in range(lines[0].count("y")):
    newLine += "y"
for i in range(lines[0].count("o")):
    newLine += "o"

distance = 0
currNum = 1
for char in newLine[0:]:
    nextNum = ToNum(char)
    if currNum < nextNum:
        distance += (nextNum - currNum)
        currNum = nextNum
    elif currNum == nextNum:
        distance += 6
        currNum = nextNum
    else:
        distance += (6 - currNum + nextNum)
        currNum = nextNum
print(distance)