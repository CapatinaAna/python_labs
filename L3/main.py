from helpers import read_integer_in_range
import palindromeChecker
import factorialCalculator
import distanceBetweenPoints


def show_menu():
    print()
    print("===== LABORATOR 3 =====")
    print("1. Verificare palindrom")
    print("2. Calcul factorial")
    print("3. Distanța dintre două puncte")
    print("0. Ieșire")


def main():
    while True:
        show_menu()
        choice = read_integer_in_range("Alege o opțiune: ", 0, 3)

        match choice:
            case 1:
                palindromeChecker.run()
            case 2:
                factorialCalculator.run()
            case 3:
                distanceBetweenPoints.run()
            case 0:
                print("La revedere!")
                break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram oprit. La revedere!")