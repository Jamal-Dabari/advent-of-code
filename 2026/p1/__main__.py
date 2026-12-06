import pathlib as p


def find_highest_nums(occurances: dict) -> int:
    id = 1
    occurance_sorted_highest = dict(
        sorted(occurances.items(), key=lambda item: item[1], reverse=True)
    )

    top_3 = list(occurance_sorted_highest.keys())[:3]

    for num in top_3:
        id *= num

    return id


def find_lowest_nums(occurances: dict) -> int:
    id = 1
    occurance_sorted_lowest = dict(
        sorted(occurances.items(), key=lambda item: item[1], reverse=False)
    )

    bottom_3 = list(occurance_sorted_lowest.keys())[:3]

    for num in bottom_3:
        id *= num

    return id


def main() -> None:
    file = p.Path("input.txt")
    occurances = {}

    for line in file.open():
        num = int(line)
        occurances[num] = occurances.get(num, 0) + 1

    high_id = find_highest_nums(occurances)
    low_id = find_lowest_nums(occurances)
    print("high id: %s" % high_id)
    print("low id: %s" % low_id)


if __name__ == "__main__":
    main()
