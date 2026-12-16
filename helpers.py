import math
import re


def read_integer(message):
    """Cere un număr întreg (pozitiv, negativ sau 0), până când e valid."""
    while True:
        text = input(message).strip()

        try:
            return int(text)
        except ValueError:
            print("Eroare: trebuie să introduci un număr întreg (ex: 7), nu text sau zecimale. Încearcă din nou.")


def read_integer_in_range(message, minimum, maximum):
    """Cere un număr întreg între minimum și maximum, până când e valid."""
    while True:
        text = input(message).strip()

        try:
            number = int(text)
        except ValueError:
            print("Eroare: trebuie să introduci un număr întreg (ex: 10), nu text sau zecimale. Încearcă din nou.")
            continue

        if minimum <= number <= maximum:
            return number

        print(f"Eroare: numărul trebuie să fie între {minimum} și {maximum}. Încearcă din nou.")


def read_float(message, minimum, maximum):
    """Cere un număr (cu zecimale) între minimum și maximum, până când e valid."""
    while True:
        text = input(message).strip().replace(",", ".")

        try:
            number = float(text)
        except ValueError:
            print("Eroare: trebuie să introduci un număr, nu text. Încearcă din nou.")
            continue

        if not math.isfinite(number):
            print("Eroare: 'nan' și 'inf' nu sunt numere valide. Încearcă din nou.")
            continue

        if minimum <= number <= maximum:
            return number

        print(f"Eroare: valoarea trebuie să fie între {minimum} și {maximum}. Încearcă din nou.")


def ask_to_continue():
    """Întreabă dacă utilizatorul continuă sau se oprește.
    Returnează True pentru continuă, False pentru stop."""
    print()
    print("Ce vrei să faci?")
    print("1. Continuă (alt test)")
    print("2. Stop (înapoi la meniu)")

    while True:
        answer = input("Alege 1 sau 2: ").strip().lower()

        if answer in ("1", "c", "continua", "continuă"):
            return True
        if answer in ("2", "s", "stop"):
            return False

        print("Alegere invalidă, încearcă din nou.")

def read_word(message):
    """Cere un cuvânt format doar din litere, până când e valid."""
    while True:
        text = input(message).strip()

        if not text:
            print("Eroare: nu ai scris nimic. Încearcă din nou.")
            continue

        if not text.isalpha():
            print("Eroare: cuvântul trebuie să conțină doar litere (fără cifre, spații sau simboluri). Încearcă din nou.")
            continue

        return text

MAX_ITEMS = 10000  # câte elemente acceptăm într-o listă


def split_items(text):
    """Împarte textul după virgulă. Returnează None dacă o poziție e goală."""
    items = [item.strip() for item in text.split(",")]

    if "" in items:
        return None

    return items


def read_integer_list(message):
    """Cere numere întregi separate prin virgulă, până când lista e validă."""
    while True:
        text = input(message).strip()

        if not text:
            print("Eroare: nu ai scris nimic. Încearcă din nou.")
            continue

        items = split_items(text)

        if items is None:
            print("Eroare: ai o virgulă în plus sau un element gol (ex: '1,,2' sau '1, 2,'). Încearcă din nou.")
            continue

        if len(items) > MAX_ITEMS:
            print(f"Eroare: poți introduce cel mult {MAX_ITEMS} elemente. Încearcă din nou.")
            continue

        numbers = []
        valid = True

        for item in items:
            try:
                numbers.append(int(item))
            except ValueError:
                print(f"Eroare: '{item}' nu este un număr întreg. Încearcă din nou.")
                valid = False
                break

        if valid:
            return numbers


def parse_value(text):
    """Transformă textul în int, apoi în float, altfel îl lasă text."""
    try:
        return int(text)
    except ValueError:
        pass

    try:
        number = float(text)
        if math.isfinite(number):
            return number
    except ValueError:
        pass

    return text


def read_values(message):
    """Cere valori separate prin virgulă (numere sau text), până când sunt valide."""
    while True:
        text = input(message).strip()

        if not text:
            print("Eroare: nu ai scris nimic. Încearcă din nou.")
            continue

        items = split_items(text)

        if items is None:
            print("Eroare: ai o virgulă în plus sau un element gol (ex: '1,,2' sau '1, 2,'). Încearcă din nou.")
            continue

        if len(items) > MAX_ITEMS:
            print(f"Eroare: poți introduce cel mult {MAX_ITEMS} elemente. Încearcă din nou.")
            continue

        return [parse_value(item) for item in items]


def read_value(message):
    """Cere o singură valoare (număr sau text), nevidă."""
    while True:
        text = input(message).strip()

        if not text:
            print("Eroare: nu ai scris nimic. Încearcă din nou.")
            continue

        return parse_value(text)

MAX_TEXT_LENGTH = 10000

# un cuvânt = litere/cifre, cu cratimă sau apostrof în interior (ex: "s-au")
WORD_PATTERN = re.compile(r"\w+(?:[-']\w+)*")


def tokenize(text):
    """Returnează lista cuvintelor din text, cu litere mici și fără punctuație."""
    return WORD_PATTERN.findall(text.lower())


def read_text(message):
    """Cere un text care conține cel puțin un cuvânt, până când e valid."""
    while True:
        text = input(message).strip()

        if not text:
            print("Eroare: nu ai scris nimic. Încearcă din nou.")
            continue

        if len(text) > MAX_TEXT_LENGTH:
            print(f"Eroare: textul poate avea cel mult {MAX_TEXT_LENGTH} caractere. Încearcă din nou.")
            continue

        if not tokenize(text):
            print("Eroare: textul trebuie să conțină cel puțin un cuvânt (nu doar semne de punctuație). Încearcă din nou.")
            continue

        return text

def read_line(message):
    """Cere o linie de text nevidă (orice caractere), până când e validă."""
    while True:
        text = input(message).strip()

        if not text:
            print("Eroare: nu ai scris nimic. Încearcă din nou.")
            continue

        if len(text) > MAX_TEXT_LENGTH:
            print(f"Eroare: textul poate avea cel mult {MAX_TEXT_LENGTH} caractere. Încearcă din nou.")
            continue

        return text