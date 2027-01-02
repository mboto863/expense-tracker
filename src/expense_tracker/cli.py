import argparse


def main() -> int:

    parser = argparse.ArgumentParser(description="Expense tracker CLI")
    subparsers = parser.add_subparsers(help="subcommand help")

    add_expense_parser = subparsers.add_parser("add", help="Add an expense")
    delete_expense_parser = subparsers.add_parser("delete", help="Delete an expense")
    list_parser = subparsers.add_parser("list", help="List expenses")
    summary_parser = subparsers.add_parser("summary", help="View a summary of expenses")

    add_expense_parser.add_argument(
        "--description", help="A description of the expense being added"
    )
    add_expense_parser.add_argument(
        "--amount", help="The amount of the expense being added"
    )

    args = parser.parse_args()

    return 0
