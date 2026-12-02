from collections import Counter


def parse_line(input: str):
    splits = input.split(" ")
    return {"source": int(splits[1]), "destination": int(splits[0]), "range": int(splits[2])}

def parse_map(f):
    f.readline() # header
    ranges = []
    while True:
        line = f.readline()
        if len(line) > 1:
            ranges.append(parse_line(line))
            continue
        break
    return ranges

def main():
    f = open("input.txt", "r")
    seeds = [int(x) for x in f.readline().split("seeds: ")[1].split(" ")]
    f.readline() # empty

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
        seed_mappings[seed] = seed
        for mapping in maps:
            found_map = False
            for map in mapping:
                if found_map:
                    continue
                source = map["source"]
                dest = map["destination"]
                range = map["range"]
                if(source <= seed_mappings[seed] and seed_mappings[seed] < (source + range)):
                    seed_mappings[seed] = (seed_mappings[seed] - source) + dest
                    found_map = True
                    continue
    counted = Counter(seed_mappings)
    print(counted.most_common()[-1:][0][1])



main()
