from helpers import read_integer_in_range
import temperatureConverter
import numberChecker
import interestCalculator


def show_menu():
    print()
    print("===== LABORATOR 1 =====")
    print("1. Conversie Celsius -> Fahrenheit")
    print("2. Par sau impar")
    print("3. Calculator de dobândă")
    print("0. Ieșire")


def main():
    while True:
        show_menu()
        choice = read_integer_in_range("Alege o opțiune: ", 0, 3)

        match choice:
            case 1:
                temperatureConverter.run()
            case 2:
                numberChecker.run()
            case 3:
                interestCalculator.run()
            case 0:
                print("La revedere!")
                break


if __name__ == "__main__":
    main()