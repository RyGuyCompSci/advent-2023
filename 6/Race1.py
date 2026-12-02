import math
import re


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
        times = f.readline().replace("\n", "")
        times = re.sub(r"\s+", "|", times).split("|")[1:]
        times = [int(x) for x in times]
        distances = f.readline().replace("\n", "")
        distances = re.sub(r"\s+", "|", distances).split("|")[1:]
        distances = [int(x) for x in distances]
        records = []
        for i in range(len(times)):
            records.append(get_times_that_beat(times[i], distances[i]))
        print(records)
        print(math.prod(records))


main()
