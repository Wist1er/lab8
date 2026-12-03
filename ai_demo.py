import argparse

from ai_client import ask_ai


def main() -> None:
    parser = argparse.ArgumentParser(description="Демонстрация внешнего ИИ API")
    parser.add_argument("prompt", help="Запрос для ИИ")
    args = parser.parse_args()

    print(ask_ai(args.prompt))


if __name__ == "__main__":
    main()
