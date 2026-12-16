from helpers import read_line, ask_to_continue


def reverse_words(sentence):
    """Inversează ordinea cuvintelor și elimină spațiile suplimentare."""
    words = sentence.split()  # split() fără argument ignoră spațiile multiple
    return " ".join(reversed(words))


def run():
    while True:
        sentence = read_line("Introdu o propoziție: ")

        print(f"Rezultat: {reverse_words(sentence)}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()