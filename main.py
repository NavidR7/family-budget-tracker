# AI DEVELOPMENT LOG
#
# Copilot Prompt 1:
# I want to create a beginner-friendly Python family budget tracker. The user should enter the monthly income, add expenses with categories, see totals for each category, find the biggest category, compare spending to income, and save everything to a file so it loads next time. Help me plan the program and the functions before we write code.
#
# Copilot Prompt 2:
# Write the program in main.py using that plan. Use a menu loop, a dictionary for the categories, at least 3 functions, and save and load the expenses with a CSV file.
#
# Copilot Prompt 3:
# Add input validation so the program does not crash if I type letters instead of a number or enter a negative amount. Keep asking until the input is good.
#
# Copilot Prompt 4:
# Add a monthly summary option that shows each category total, what percent of the income it is, the biggest category, and whether we are over or under budget.
#
# Copilot Prompt 5:
# Explain how the save and load functions work, and help me test the program with a few different inputs to see if anything breaks.
#
# Copilot Prompt 6:
# Make the program look nicer in the terminal without adding any packages. Add a title banner at the top, divider lines between sections, line up the category names and amounts in neat columns in the summary, and use simple ANSI colors: green for under budget, red for over budget, and yellow for the "Heads up" warning. Do not change the AI DEVELOPMENT LOG comments at the top, and keep the Heads up warning check in show_summary working the same way.
#
# One problem or bug I encountered:
# When I added my own warning for big categories I put the print line at the wrong indent. Python gave me "IndentationError: expected an indented block after 'if' statement on line 125" and the program would not even start.
#
# How I fixed it:
# I looked at the line number in the error and saw my print was lined up with the if instead of inside it. I moved it in with Tab so it is inside the if block, saved, ran python main.py again and it worked.
#
# One change I made myself without Copilot:
# In show_summary I added an if check that prints "Heads up, this category is over 30% of your income" under any category that takes more than 30% of the monthly income.
#
# One feature of my project that I am most proud of:
# The monthly summary. It shows every category total, what percent of income it is, the biggest category, and if we are over or under budget. With four kids that is the stuff I actually want to know.
#
# 1. What does your program do?
# It is a budget tracker for a family. You set the monthly income, add expenses with a category like Food or Housing, and view a monthly summary. Everything saves to budget.csv so it is still there next time you run it.
#
# 2. Explain two important functions in your program.
# get_amount asks for a number and keeps asking until it gets a real positive number. It is needed so the program does not crash if someone types letters or a negative amount.
# show_summary adds up each category, works out the percent of income, finds the biggest category and says if we are over or under budget. That is the main point of the program.
#
# 3. What was one problem you encountered while building the project?
# My own change caused an IndentationError because my print line was not indented inside the if. I fixed it by moving it in so it belongs to the if, then ran it again to check.
#
# 4. What did Copilot help you with the most?
# Saving and loading the data. Copilot wrote save_budget and load_budget with the csv module, and in prompt 5 it explained that load_budget reads budget.csv when the program starts and starts empty if the file is not there yet.

import csv
import math
from pathlib import Path


DATA_FILE = Path("budget.csv")
CSV_FIELDS = ["record_type", "amount", "category", "description"]
DIVIDER = "=" * 58
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
RESET = "\033[0m"


def print_banner():
    print(DIVIDER)
    print("FAMILY BUDGET TRACKER".center(len(DIVIDER)))
    print(DIVIDER)


def load_budget(filename=DATA_FILE):
    """Load monthly income and categorized expenses from a CSV file."""
    budget = {"income": 0.0, "categories": {}}

    try:
        with open(filename, "r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                record_type = row["record_type"]
                amount = float(row["amount"])

                if record_type == "income":
                    budget["income"] = amount
                elif record_type == "expense":
                    category = row["category"]
                    expense = {
                        "amount": amount,
                        "description": row["description"],
                    }
                    budget["categories"].setdefault(category, []).append(expense)
    except FileNotFoundError:
        pass

    return budget


def save_budget(budget, filename=DATA_FILE):
    """Save monthly income and categorized expenses to a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerow(
            {
                "record_type": "income",
                "amount": budget["income"],
                "category": "",
                "description": "",
            }
        )

        for category, expenses in budget["categories"].items():
            for expense in expenses:
                writer.writerow(
                    {
                        "record_type": "expense",
                        "amount": expense["amount"],
                        "category": category,
                        "description": expense["description"],
                    }
                )


def get_amount(prompt, allow_zero=False):
    """Ask until the user enters a valid amount."""
    while True:
        try:
            amount = float(input(prompt))
            if math.isfinite(amount) and (
                amount > 0 or (allow_zero and amount == 0)
            ):
                return amount
        except ValueError:
            print("Please enter a valid number.")
            continue

        if allow_zero:
            print("Please enter a finite amount of zero or greater.")
        else:
            print("Please enter a finite amount greater than zero.")


def update_income(budget):
    budget["income"] = get_amount("Enter monthly income: $", allow_zero=True)
    print("Monthly income updated.")


def add_expense(budget):
    amount = get_amount("Enter expense amount: $")
    category = input("Enter expense category: ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter expense category: ").strip()

    description = input("Enter a description (optional): ").strip()
    expense = {"amount": amount, "description": description}
    budget["categories"].setdefault(category, []).append(expense)
    print("Expense added.")


def get_category_totals(categories):
    """Return the total spending for each category."""
    return {
        category: sum(expense["amount"] for expense in expenses)
        for category, expenses in categories.items()
    }


def show_summary(budget):
    category_totals = get_category_totals(budget["categories"])
    total_spending = sum(category_totals.values())
    remaining = budget["income"] - total_spending

    print(f"\n{DIVIDER}")
    print("MONTHLY BUDGET SUMMARY")
    print(DIVIDER)
    print(f"Income:         ${budget['income']:.2f}")
    print(f"Total spending: ${total_spending:.2f}")

    print(f"\n{DIVIDER}")
    print("SPENDING BY CATEGORY")
    print(DIVIDER)
    if category_totals:
        category_width = max(
            len("Category"),
            max(len(category) for category in category_totals),
        )
        print(
            f"{'Category':<{category_width}}  "
            f"{'Amount':>12}  {'% of income':>14}"
        )
        for category, total in sorted(category_totals.items()):
            if budget["income"] > 0:
                percentage = total / budget["income"] * 100
                percentage_text = f"{percentage:.1f}%"
            else:
                percentage_text = "N/A"
            print(
                f"{category:<{category_width}}  "
                f"${total:>11.2f}  {percentage_text:>14}"
            )
            if budget["income"] > 0 and total / budget["income"] > 0.3:
                warning = "Heads up, this category is over 30% of your income"
                print(f"{YELLOW}{warning}{RESET}")

        print(f"\n{DIVIDER}")
        biggest_category = max(category_totals, key=category_totals.get)
        print(
            f"Biggest category: {biggest_category} "
            f"(${category_totals[biggest_category]:.2f})"
        )
    else:
        print("No expenses have been added yet.")

    print(f"\n{DIVIDER}")
    if remaining > 0:
        status = f"Under budget by: ${remaining:.2f}"
        print(f"{GREEN}{status}{RESET}")
    elif remaining < 0:
        status = f"Over budget by:  ${abs(remaining):.2f}"
        print(f"{RED}{status}{RESET}")
    else:
        print("On budget.")
    print(DIVIDER)


def main():
    budget = load_budget()
    print_banner()

    while True:
        print(f"\n{DIVIDER}")
        print("MAIN MENU")
        print(DIVIDER)
        print("1. Update monthly income")
        print("2. Add an expense")
        print("3. View monthly summary")
        print("4. Save and quit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            update_income(budget)
            save_budget(budget)
        elif choice == "2":
            add_expense(budget)
            save_budget(budget)
        elif choice == "3":
            show_summary(budget)
        elif choice == "4":
            save_budget(budget)
            print(f"Budget saved to {DATA_FILE}. Goodbye!")
            break
        else:
            print("Please choose an option from 1 to 4.\n")


if __name__ == "__main__":
    main()
