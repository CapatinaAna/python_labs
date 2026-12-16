from helpers import read_line, ask_to_continue


def run_length_encoding(text):
    """Comprimă grupurile de caractere identice consecutive: 'aaab' -> 'a3b1'."""
    if not text:
        return ""

    parts = []
    current = text[0]
    count = 1

    for character in text[1:]:
        if character == current:
            count += 1
        else:
            parts.append(f"{current}{count}")
            current = character
            count = 1

    parts.append(f"{current}{count}")  # ultimul grup rămâne de adăugat
    return "".join(parts)


def run():
    while True:
        text = read_line("Introdu un text: ")

        print(f"Rezultat: {run_length_encoding(text)}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()