import argparse

from calculator import Calculator


OPERATIONS = {
    "add": Calculator.add,
    "subtract": Calculator.subtract,
    "multiply": Calculator.multiply,
    "divide": Calculator.divide,
}


def build_parser() -> argparse.ArgumentParser:
    """Среднее №8 — простой CLI-модуль на argparse."""
    parser = argparse.ArgumentParser(
        description="Калькулятор CLI. Лабораторная №8, вариант 8."
    )
    parser.add_argument(
        "operation",
        choices=OPERATIONS,
        help="Операция: add, subtract, multiply или divide",
    )
    parser.add_argument("a", type=float, help="Первое число")
    parser.add_argument("b", type=float, help="Второе число")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    result = OPERATIONS[args.operation](args.a, args.b)
    print(result)


if __name__ == "__main__":
    main()
