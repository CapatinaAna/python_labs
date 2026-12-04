from helpers import read_float, ask_to_continue

MIN_CELSIUS = -273.15  # zero absolut, mai jos nu există temperaturi
MAX_CELSIUS = 1000000


class TemperatureConverter:
    """Convertește temperaturi între scări."""

    def celsius_to_fahrenheit(self, celsius):
        return celsius * 9 / 5 + 32


def run():
    converter = TemperatureConverter()

    while True:
        celsius = read_float("Introdu temperatura în grade Celsius: ", MIN_CELSIUS, MAX_CELSIUS)
        fahrenheit = converter.celsius_to_fahrenheit(celsius)
        print(f"{celsius} °C = {fahrenheit:.2f} °F")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()