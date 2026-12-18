def parseInput(file):
    with open(file, "r") as f:
        return f.read()

# input = parseInput("example.in").split("\n")[:-1]
input = parseInput("input.in").split("\n")[:-1]

def part1():
    frequencies = {}
    for num in input:
        if num in frequencies:
            frequencies[num] += 1
        else:
            frequencies[num] = 1
    sorted_frequencies = sorted(frequencies.items(), key=lambda x: x[1], reverse=True)
    first = int(sorted_frequencies[0][0])
    second = int(sorted_frequencies[1][0])
    third = int(sorted_frequencies[2][0])
    print(first * second * third)

def part2():
    frequencies = {}
    for num in input:
        if num in frequencies:
            frequencies[num] += 1
        else:
            frequencies[num] = 1
    sorted_frequencies = sorted(frequencies.items(), key=lambda x: x[1], reverse=True)
    first = int(sorted_frequencies[-1][0])
    second = int(sorted_frequencies[-2][0])
    third = int(sorted_frequencies[-3][0])
    print(first * second * third)

part2()
