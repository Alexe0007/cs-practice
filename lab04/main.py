import sys

from stats import average_by_city, read_valid, warmest_city


def main():
    lines = sys.stdin.read().splitlines()
    records = read_valid(lines)

    print(len(records))
    print(0)
    print(average_by_city(records)[warmest_city(records)])


if __name__ == "__main__":
    main()
