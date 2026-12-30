print("Here")
import argparse

parser = argparse.ArgumentParser(description="Expense tracker CLI")

parser.add_argument("--description")

args = parser.parse_args()
print(args.description)
