def readFile(filename):
    with open(filename) as f:
        return f.readline().rstrip()
            

if __name__ == "__main__":
    instructions = readFile("input")
    weights = "oygbvr"
    instructions = sorted(instructions, key=lambda x: weights.index(x), reverse=True)
    elements = []
    for i in instructions:
        if elements and elements[-1][0] == i:
            elements[-1][1] += 1
        else:
            elements.append([i, 1])

    distance = 0
    weight = 6
    for el in elements:
        w = weights.find(el[0]) + 1
        distance += el[1] * 6 - (weight - w)
        weight = w

    print(distance)