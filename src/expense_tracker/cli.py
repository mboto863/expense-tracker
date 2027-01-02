import argparse
from pathlib import Path
from expense_tracker import service

DEFAULT_DB = Path.home() / ".expense_tracker" / "expenses.json"


def main(argv=None) -> int:

    parser = argparse.ArgumentParser(description="Expense tracker CLI")
    subparsers = parser.add_subparsers(help="subcommand help")

    add = subparsers.add("add", help="Add an expense")
    delete = subparsers.add("delete", help="Delete an expense")
    ls = subparsers.add("list", help="List expenses")
    summary = subparsers.add("summary", help="View a summary of expenses")

    add.add_argument("--description", help="A description of the expense being added")
    add.add_argument(
        "--amount", type=float, help="The amount of the expense being added"
    )
    add.add_argument("--category", default="General")
    add.set_defaults(func=cmd_add)

    delete.add_argument("--id", "Id of the expense to be deleted")
    delete.set_defaults(func=cmd_delete)

    ls.set_defaults(func=cmd_ls)

    summary.add_argument("--month", "Filter by month")
    summary.set_defaults(func=cmd_summary)

    args = parser.parse_args(argv)
    return args.func(args)
