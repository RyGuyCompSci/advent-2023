import collections


card_map = {
    "A": 14,
    "K": 13,
    "Q": 12,
    "J": 11,
    "T": 10,
    "9": 9,
    "8": 8,
    "7": 7,
    "6": 6,
    "5": 5,
    "4": 4,
    "3": 3,
    "2": 2
}

FIVE_OF_A_KIND = 6
FOUR_OF_A_KIND = 5
FULL_HOUSE = 4
THREE_OF_A_KIND = 3
TWO_PAIR = 2
ONE_PAIR = 1
HIGH_CARD = 0


def rank_hand(hand) -> int:
    counts = collections.Counter(hand)
    count_length = len(counts)
    if count_length == 1:
        return FIVE_OF_A_KIND
    if count_length == 2:
        return FOUR_OF_A_KIND if max(counts.values()) == 4 else FULL_HOUSE
    if count_length == 3:
        return THREE_OF_A_KIND if max(counts.values()) == 3 else TWO_PAIR
    if count_length == 4:
        return ONE_PAIR
    return HIGH_CARD


def main():
    with open("input.txt", "r") as f:
        hands = []
        while True:
            line = f.readline().replace("\n", "")
            if len(line) < 1:
                break
            splits = line.split(" ")
            hand = splits[0]
            bid = splits[1]
            rank = rank_hand(hand)
            hands.append((rank, [card_map[x] for x in hand], bid))
        hands = sorted(hands)
        hands_length = len(hands)
        sum = 0
        for i in range(hands_length):
            rank = i + 1
            bid = int(hands[i][-1])
            adjusted_bid = bid * rank
            sum = sum + adjusted_bid
        print(sum)


main()
