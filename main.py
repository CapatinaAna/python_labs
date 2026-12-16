from helpers import read_integer_in_range
from L1 import menu as lab1
from L2 import menu as lab2
from L3 import menu as lab3
from L4 import menu as lab4
from L5 import menu as lab5
from L6 import menu as lab6


def show_menu():
    print()
    print("===== MENIU PRINCIPAL =====")
    print("1. Laborator 1")
    print("2. Laborator 2")
    print("3. Laborator 3")
    print("4. Laborator 4")
    print("5. Laborator 5")
    print("6. Laborator 6")
    print("0. Ieșire")


def run_menu():
    while True:
        show_menu()
        choice = read_integer_in_range("Alege laboratorul: ", 0, 6)

        match choice:
            case 1:
                lab1.run()
            case 2:
                lab2.run()
            case 3:
                lab3.run()
            case 4:
                lab4.run()
            case 5:
                lab5.run()
            case 6:
                lab6.run()
            case 0:
                print("La revedere!")
                break


def main():
    try:
        run_menu()
    except KeyboardInterrupt:
        print("\nProgram oprit. La revedere!")


main()