from helpers import read_line, ask_to_continue


def is_palindrome(text):
    """Returnează True dacă textul e palindrom, ignorând literele mari și spațiile."""
    cleaned = "".join(text.lower().split())  # litere mici, fără spații
    return cleaned == cleaned[::-1]


def run():
    while True:
        text = read_line("Introdu un text: ")

        print(f"Rezultat: {is_palindrome(text)}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()