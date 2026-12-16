from helpers import read_integer_in_range


def show_menu():
    print()
    print("===== LABORATOR 2 =====")
    print("1. Sistem de notare")
    print("2. Multipli")
    print("3. Ghicește numărul")
    print("4. Numere impare până la n")
    print("0. Înapoi la meniul principal")


def run():
    while True:
        show_menu()
        choice = read_integer_in_range("Alege o opțiune: ", 0, 4)

        match choice:
            case 1:
                gradingSystem.run()
            case 2:
                multiplesFinder.run()
            case 3:
                numberGuessing.run()
            case 4:
                oddNumbers.run()
            case 0:
                break