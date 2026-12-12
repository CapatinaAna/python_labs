from helpers import read_text, tokenize, ask_to_continue


def word_frequency(text):
    """Returnează un dicționar {cuvânt: număr de apariții}, fără majuscule și punctuație."""
    frequency = {}

    for word in tokenize(text):
        frequency[word] = frequency.get(word, 0) + 1

    return frequency


def run():
    while True:
        text = read_text("Introdu un text: ")

        print(word_frequency(text))

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()