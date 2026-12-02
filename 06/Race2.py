def get_times_that_beat(milis: int, record: int) -> int:
    start_of_wins = -1
    end_of_wins = -1
    for i in range(milis):
        if (milis - i) * i > record:
            start_of_wins = i
            break
    for i in range(milis - 1, 0, -1):
        if (milis - i) * i > record:
            end_of_wins = i + 1
            break
    return end_of_wins - start_of_wins

def main():
    with open("input.txt", "r") as f:
        time = int(f.readline().replace("Time:", "").replace("\n", "").replace(" ", ""))
        distance = int(f.readline().replace("Distance:", "").replace("\n", "").replace(" ", ""))
        print(get_times_that_beat(time, distance))


main()
