# Campus Rover · ECE 160 · MIT License (see ../LICENSE-CODE.txt)
import re
import sys


def plan_route(charge, reserve, costs):
    completed = 0
    for cost in costs:
        projected = charge - cost
        # A leg may end at the reserve. A rejected leg consumes no charge.
        if projected < reserve:
            break
        charge = projected
        completed += 1
    return completed, charge


def read_route(text):
    fields = text.split()
    if not 4 <= len(fields) <= 11:
        return None
    # Each space-separated field must be one whole number, with an optional sign.
    if any(re.fullmatch(r"[+-]?[0-9]+", field) is None for field in fields):
        return None
    try:
        charge, reserve, count, *costs = map(int, fields)
    except ValueError:
        return None
    if not 0 <= reserve <= charge <= 100 or count != len(costs):
        return None
    if any(cost < 1 or cost > 100 for cost in costs):
        return None
    return charge, reserve, costs


def main():
    route = read_route(sys.stdin.read())
    if route is None:
        print("Invalid route input", file=sys.stderr)
        return 1
    completed, charge = plan_route(*route)
    print(f"Legs completed {completed}")
    print(f"Final charge {charge}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
