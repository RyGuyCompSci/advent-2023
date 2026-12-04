import math


def get_iterations(
    start: str, map: dict, directions: str, num_iterations=5
) -> list[int]:
    count = 0
    current = start
    iterations = []
    while True:
        if current[2] == "Z":
            iterations.append(count)
            if len(iterations) == num_iterations:
                return iterations
        current = map[current][directions[count % len(directions)]]
        count = count + 1


def main():
    instructions = ""
    starting_directions = []
    directions = {}
    with open("input.txt", "r") as f:
        instructions = f.readline().replace("\n", "")
        f.readline()  # empty
        for line in f:
            instruction = line[0:3]
            left = line[7:10]
            right = line[12:15]
            if instruction[2] == "A":
                starting_directions.append(instruction)
            directions[instruction] = {"L": left, "R": right}
    iterations = []
    for i in starting_directions:
        iterations.append(get_iterations(i, directions, instructions)[0])
    print(math.lcm(*iterations))


main()
