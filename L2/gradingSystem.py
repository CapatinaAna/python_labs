from helpers import read_float, ask_to_continue


class GradeCalculator:
    """Transformă un scor procentual într-o notă cu litere."""

    def get_grade(self, score):
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"


def run():
    calculator = GradeCalculator()

    while True:
        score = read_float("Introdu scorul procentual (0-100): ", 0, 100)
        grade = calculator.get_grade(score)
        print(f"Scor: {score} -> Nota {grade}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    run()