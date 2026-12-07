def readFile(filename):
    with open(filename) as f:
        return [int(line.rstrip()) for line in f.readlines()]

def mostCommon(list):
    return sorted(set(list), key=list.count, reverse=True)[:3]
            

if __name__ == "__main__":
    elements = mostCommon(readFile("input"))

    p = 1
    for i in elements:
        p *= i
    print(p)
