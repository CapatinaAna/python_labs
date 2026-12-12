from helpers import read_integer_list, read_integer, ask_to_continue


def unique_pair_sum(numbers, target):
    """Returnează mulțimea perechilor unice (a, b), a <= b, cu a + b = target."""
    seen = set()
    pairs = set()

    for number in numbers:
        complement = target - number

        if complement in seen:
            pairs.add((min(number, complement), max(number, complement)))

        seen.add(number)

    return pairs


def run():
    while True:
        numbers = read_integer_list("Introdu numere întregi separate prin virgulă (ex: 1, 2, 3, 4): ")
        target = read_integer("Introdu valoarea țintă: ")

        pairs = unique_pair_sum(numbers, target)

        if pairs:
            text = ", ".join(str(pair) for pair in sorted(pairs))
            print("{" + text + "}")
        else:
            print(f"Nu există perechi cu suma {target}.")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()