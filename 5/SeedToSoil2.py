from collections import Counter


def parse_line(input: str):
    return [int(x) for x in input.split(" ")]


def parse_map(f):
    f.readline()  # header
    ranges = []
    while True:
        line = f.readline()
        if len(line) > 1:
            ranges.append(parse_line(line))
            continue
        break
    return ranges


def map_seed_to_location(seed: int, maps) -> int:
    seed_value = seed
    for mapping in maps:
        for map in mapping:
            dest = map[0]
            source = map[1]
            map_range = map[2]
            if (source <= seed_value and seed_value < (source + map_range)):
                seed_value = (seed_value - source) + dest
                break
    return seed_value


def main():
    f = open("input.txt", "r")
    seeds = [int(x) for x in f.readline().split("seeds: ")[1].split(" ")]
    f.readline()  # empty

    seed_to_soil_map = parse_map(f)
    soil_to_fertilizer_map = parse_map(f)
    fertilizer_to_water_map = parse_map(f)
    water_to_light_map = parse_map(f)
    light_to_temperature_map = parse_map(f)
    temperature_to_humidity_map = parse_map(f)
    humidity_to_location_map = parse_map(f)
    maps = [
        seed_to_soil_map,
        soil_to_fertilizer_map,
        fertilizer_to_water_map,
        water_to_light_map,
        light_to_temperature_map,
        temperature_to_humidity_map,
        humidity_to_location_map
    ]
    seed_mappings = {}
    for i in range(0, len(seeds), 2):
        for j in range(0, seeds[i+1]):
            seed = seeds[i] + j
            seed_mappings[seed] = map_seed_to_location(seed, maps)

        # Get high and low
        # if high is lower than low, there's a reset in the middle
        # otherwise, we can assume low is the lowest (I think)
        # Work it backwards. Find the smallest number in a map that we want to shoot to be under,
        # then do that for each map in reverse order to see what values would work best.

        # seed_min = seeds[i]  # seed
        # seed_max = seeds[i] + seeds[i+1]  # seed + range
        # low = 0
        # high = seed_max - seed_min
        # middle = int(high - low / 2)
        # counter = 0
        # while high > low:
        #     if counter > 10:
        #         break
        #     print(seed_min)
        #     print(low)
        #     print(high)
        #     low_location = map_seed_to_location(seed_min, maps)
        #     middle_location = map_seed_to_location(seed_min + middle, maps)
        #     high_location = map_seed_to_location(seed_max, maps)

        #     if low_location < middle_location < high_location:
        #         high = middle
        #     elif low_location > middle_location > high_location:
        #         low = middle
        #     middle = int(high - low / 2)
        #     counter = counter + 1

        # seed_mappings[seed_min +
        #               middle] = map_seed_to_location(seed_min + middle, maps)
    # print(seed_mappings)
    counted = Counter(seed_mappings)
    print(counted.most_common()[-1:][0][1])


main()
