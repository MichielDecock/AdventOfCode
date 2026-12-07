def readFile(filename):
    with open(filename) as f:
        return f.readline().rstrip()
            

if __name__ == "__main__":
    instructions = readFile("input")

    distance = 0
    pattern = "roygbv"
    reference = pattern
    while instructions:
        if len(reference) < 7:
            reference += pattern
        hit = reference.find(instructions[0], 1)
        if hit == -1:
            print("shouldn't happen")
            continue
        distance += hit
        instructions = instructions[1:]
        reference = reference[hit:]


    print(distance)