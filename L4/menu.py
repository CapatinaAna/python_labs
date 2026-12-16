from helpers import read_integer_in_range


def show_menu():
    print()
    print("===== LABORATOR 4 =====")
    print("1. Maximul și minimul dintr-o listă")
    print("2. Căutare element într-un tuplu")
    print("3. Eliminare duplicate")
    print("0. Înapoi la meniul principal")


def run():
    while True:
        show_menu()
        choice = read_integer_in_range("Alege o opțiune: ", 0, 3)

        match choice:
            case 1:
                maximumMinimum.run()
            case 2:
                tupleElementSearch.run()
            case 3:
                removeDuplicates.run()
            case 0:
                break