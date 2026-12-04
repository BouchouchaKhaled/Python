class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False
        self.ledger.append({"amount": -amount, "description": description})
        return True

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, f"Transfer to {category.name}")
        category.deposit(amount, f"Transfer from {self.name}")
        return True

    def __str__(self):
        title = f"{self.name:*^30}\n"
        items = ""
        for entry in self.ledger:
            desc = f"{entry['description']:<23.23}"
            amt = f"{entry['amount']:>7.2f}"
            items += f"{desc}{amt}\n"
        total = f"Total: {self.get_balance():.2f}"
        return title + items + total


def create_spend_chart(categories):
    spent_per_category = [
        sum(-item["amount"] for item in cat.ledger if item["amount"] < 0)
        for cat in categories
    ]
    total_spent = sum(spent_per_category)

    percentages = [
        int(((spent / total_spent) * 100) // 10) * 10 if total_spent > 0 else 0
        for spent in spent_per_category
    ]

    lines = ["Percentage spent by category"]

    for level in range(100, -1, -10):
        row = f"{level:>3}| "
        for pct in percentages:
            row += "o  " if pct >= level else "   "
        lines.append(row)

    dash_line = "    " + "-" * (len(categories) * 3 + 1)
    lines.append(dash_line)

    max_len = max((len(cat.name) for cat in categories), default=0)
    for i in range(max_len):
        name_row = "     "
        for cat in categories:
            char = cat.name[i] if i < len(cat.name) else " "
            name_row += f"{char}  "
        lines.append(name_row)

    return "\n".join(lines)

food = Category("Food")
clothing = Category("Clothing")
auto = Category("Auto")

# 1. Deposit & balance
food.deposit(1000, "initial deposit")
food.deposit(50)
assert food.ledger[0] == {"amount": 1000, "description": "initial deposit"}
assert food.ledger[1] == {"amount": 50, "description": ""}
assert food.get_balance() == 1050

# 2. check_funds & withdraw
assert food.check_funds(2000) is False
assert food.withdraw(2000, "too big") is False
assert food.withdraw(10.15, "groceries") is True
assert food.withdraw(15.89, "restaurant and more food for dessert") is True
assert round(food.get_balance(), 2) == 1023.96

# 3. Transfer
assert food.transfer(100, clothing) is True
assert clothing.get_balance() == 100
assert round(food.get_balance(), 2) == 923.96
assert clothing.transfer(500, food) is False  # ma3ndouch drahem

# 4. Print Category
print(food)
print("-" * 30)

# 5. Spend chart
clothing.deposit(500, "init")
clothing.withdraw(30, "shirt")
auto.deposit(500, "init")
auto.withdraw(10, "gas")

chart = create_spend_chart([food, clothing, auto])
assert not chart.endswith("\n")
assert chart.startswith("Percentage spent by category\n")
print(chart)
   