from helpers import read_integer_list, ask_to_continue


def remove_duplicates(numbers):
    """Elimină duplicatele, păstrând ordinea primei apariții."""
    seen = set()
    unique = []

    for number in numbers:
        if number not in seen:
            seen.add(number)
            unique.append(number)

    return unique


def run():
    while True:
        numbers = read_integer_list("Introdu numere întregi separate prin virgulă (ex: 1, 1, 2, 3): ")

        unique = remove_duplicates(numbers)
        print(f"Lista unică: {', '.join(map(str, unique))}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()