import argparse


def main() -> None:
    print("Here")

    parser = argparse.ArgumentParser(description="Expense tracker CLI")
    subparsers = parser.add_subparsers(help="subcommand help")
    add_expense_parser = subparsers.add_parser("add", help="Add an expense")
    add_expense_parser.add_argument(
        "--description", help="A description of the expense being added"
    )
    add_expense_parser.add_argument(
        "--amount", help="The amount of the expense being added"
    )

    args = parser.parse_args()
    print(args.description)
