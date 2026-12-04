with open('d3input.txt') as file:
    lines = file.read().splitlines()

class Coordinate():
    def __init__(self,x,y):
        self.x = x
        self.y = y

#def square as 4 coordinates
class Square():
    def __init__(self, a,b,c,d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.area = (b.x-a.x)*(c.y-a.y)

#Assemble lines into grid
grid = []
for line in lines:
    row = []
    for char in line:
        row.append(char)
    grid.append(row)

#create empty list of squares
squares = []

rowC = -1
for row in grid:
    rowC += 1
    cellC = -1
    for cell in row:
        cellC += 1
        for cell2 in range()
