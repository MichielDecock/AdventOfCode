def readFile(filename):
    with open(filename) as f:
        return [int(line.rstrip()) for line in f.readlines()]

def leastCommon(list):
    return sorted(set(list), key=list.count)[:3]
            

if __name__ == "__main__":
    elements = leastCommon(readFile("input"))

    p = 1
    for i in elements:
        p *= i
    print(p)
