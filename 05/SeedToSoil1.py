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
            if (source <= seed_value < (source + map_range)):
                seed_value = (seed_value - source) + dest
                break
    return seed_value


def main():
    f = open("test_input.txt", "r")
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
    for seed in seeds:
        seed_mappings[seed] = map_seed_to_location(seed, maps)
    print(seed_mappings)
    counted = Counter(seed_mappings)
    print(counted.most_common()[-1:][0][1])


main()
