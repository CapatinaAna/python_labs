from helpers import read_integer_in_range


def show_menu():
    print()
    print("===== LABORATOR 6 =====")
    print("1. Inversare cuvinte")
    print("2. Verificare palindrom")
    print("3. Run-Length Encoding")
    print("0. Înapoi la meniul principal")


def run():
    while True:
        show_menu()
        choice = read_integer_in_range("Alege o opțiune: ", 0, 3)

        match choice:
            case 1:
                reverseWords.run()
            case 2:
                isPalindrome.run()
            case 3:
                runLengthEncoding.run()
            case 0:
                break