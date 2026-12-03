def furthestDistance(prevChar, currentChar):
    if currentChar == prevChar:
        return 6
    elif currentChar < prevChar:
        return 6 - (prevChar - currentChar)
    else:
        return abs(currentChar - prevChar)

def furthestDistancePath(command, order, greatestDistanceOrder):
    commandDict = {}
    for char in order:
        commandDict[char] = command.count(char)
    print(commandDict)

    total = 1
    numOfCharsMoved = 1
    for char in greatestDistanceOrder:
        if(commandDict[char] != 0):
            total += (6 * (commandDict[char]) - numOfCharsMoved)
            print(total, "added", 6 * (commandDict[char]) - numOfCharsMoved)
            numOfCharsMoved = 0
        numOfCharsMoved += 1

    return total

def regularPath(command, order):
    prevChar = 0 # Because we start at r, which has index 0 in the order
    total = 0
        
    for char in command:
        currentChar = order.index(char)
        print("CurrentChar: ", currentChar, "for char", char)
        total += furthestDistance(prevChar, currentChar)
        prevChar = currentChar

    return total

order = ['r', 'o', 'y', 'g', 'b', 'v']
greatestDistanceOrder = ['r', 'v', 'b', 'g', 'y', 'o']

with open('input.txt', 'r') as f:
    command = f.readline()
    command = command.strip('\n')

    print(furthestDistancePath(command, order, greatestDistanceOrder))

