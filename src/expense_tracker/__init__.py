import argparse


def main() -> None:
    print("Here")

    parser = argparse.ArgumentParser(description="Expense tracker CLI")
    parser.add_argument("--description")

    args = parser.parse_args()
    print(args.description)
