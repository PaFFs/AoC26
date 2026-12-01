with open('d1input.txt') as file:
    lines = file.read().splitlines()

IDlist = []

for line in lines:
    if line not in IDlist:
        IDlist.append(line)

frequencies = []

for ID in IDlist:
    IDfreq = lines.count(ID)
    frequencies.append([ID,IDfreq])

frequencies = sorted(frequencies,key=lambda x: x[1],reverse=True)
print(int(frequencies[0][0])*int(frequencies[1][0])*int(frequencies[2][0]))
print(int(frequencies[-1][0])*int(frequencies[-2][0])*int(frequencies[-3][0]))