def main():
    current_instruction = "AAA"
    instructions = ""
    directions = {}
    with open("input.txt", "r") as f:
        instructions = f.readline().replace("\n", "")
        f.readline() # empty
        for line in f:
            directions[line[0:3]] = {"L": line[7:10], "R": line[12:15]}
    count = 0
    instruction_length = len(instructions)
    while True:
        if current_instruction == "ZZZ":
            break
        direction = instructions[count % instruction_length]
        current_instruction = directions[current_instruction][direction]
        count = count + 1
    print(count)

main()
