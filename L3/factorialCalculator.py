from helpers import read_word, ask_to_continue


def is_palindrome(word):
    """Returnează True dacă cuvântul se citește la fel în ambele sensuri."""
    word = word.lower()  # "Ana" trebuie să fie palindrom
    return word == word[::-1]


def run():
    while True:
        word = read_word("Introdu un cuvânt: ")

        if is_palindrome(word):
            print(f"Cuvântul '{word}' este palindrom.")
        else:
            print(f"Cuvântul '{word}' nu este palindrom.")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()