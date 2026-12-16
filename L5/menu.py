from helpers import read_integer_in_range


def show_menu():
    print()
    print("===== LABORATOR 5 =====")
    print("1. Frecvența cuvintelor")
    print("2. Perechi unice cu suma dată")
    print("3. Index inversat")
    print("0. Înapoi la meniul principal")


def run():
    while True:
        show_menu()
        choice = read_integer_in_range("Alege o opțiune: ", 0, 3)

        match choice:
            case 1:
                wordFrequency.run()
            case 2:
                uniquePairSum.run()
            case 3:
                invertedIndex.run()
            case 0:
                break