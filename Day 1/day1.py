d = {}
with open('Day 1 - input.txt', "r") as f:
    file = f.read().split("\n")
    for number in file:
        if number in d.keys():
            d[number] += 1
        else:
            d[number] = 1

sortedList = sorted(d, key=d.get, reverse=True)
maxValues = sortedList[:3]
minValues = sortedList[-4:]
print(int(maxValues[0]) * int(maxValues[1]) * int(maxValues[2]))
print(int(minValues[0]) * int(minValues[1]) * int(minValues[2]))