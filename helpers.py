import math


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