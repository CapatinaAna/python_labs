from helpers import read_float, ask_to_continue

MAX_PRINCIPAL = 1000000000
MAX_RATE = 100
MAX_YEARS = 1000


class InterestCalculator:
    """Calculează dobânda simplă."""

    def __init__(self, principal, annual_rate, years):
        self.principal = principal
        self.annual_rate = annual_rate
        self.years = years

    def calculate_interest(self):
        return (self.principal * self.annual_rate * self.years) / 100


def run():
    while True:
        principal = read_float("Introdu principalul (suma de bani): ", 0.01, MAX_PRINCIPAL)
        annual_rate = read_float("Introdu rata anuală a dobânzii (ex: 5): ", 0, MAX_RATE)
        years = read_float("Introdu timpul în ani: ", 0.01, MAX_YEARS)

        calculator = InterestCalculator(principal, annual_rate, years)
        interest = calculator.calculate_interest()

        print(f"Dobânda este: {interest:.2f}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()