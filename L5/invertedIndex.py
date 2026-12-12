from helpers import read_text, read_integer_in_range, tokenize, ask_to_continue

MAX_DOCUMENTS = 50


def inverted_index(documents):
    """Returnează {cuvânt: mulțime de indici ai documentelor în care apare}."""
    index = {}

    for position, document in enumerate(documents):
        for word in tokenize(document):
            index.setdefault(word, set()).add(position)

    return index


def format_set(numbers):
    return "{" + ", ".join(map(str, sorted(numbers))) + "}"


def run():
    while True:
        count = read_integer_in_range(
            f"Câte documente introduci (1-{MAX_DOCUMENTS})? ", 1, MAX_DOCUMENTS
        )

        documents = []
        for position in range(count):
            documents.append(read_text(f"Documentul {position}: "))

        index = inverted_index(documents)

        print()
        for word, positions in index.items():
            print(f"'{word}': {format_set(positions)}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()