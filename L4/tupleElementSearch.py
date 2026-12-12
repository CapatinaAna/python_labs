from helpers import read_values, read_value, ask_to_continue


def find_indexes(values, searched):
    """Returnează lista indecșilor la care apare valoarea căutată."""
    return [index for index, value in enumerate(values) if value == searched]


def run():
    while True:
        values = tuple(read_values("Introdu valorile separate prin virgulă (ex: 1, 2, 3): "))
        searched = read_value("Introdu valoarea căutată: ")

        print(f"Tuplu: {values}")
        indexes = find_indexes(values, searched)

        if not indexes:
            print(f"{searched} nu se regăsește în tuplu.")
        elif len(indexes) == 1:
            print(f"{searched} se regăsește în tuplu la indexul {indexes[0]}.")
        else:
            text = ", ".join(map(str, indexes))
            print(f"{searched} se regăsește în tuplu la indecșii {text}.")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()