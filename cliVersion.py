# ==========================================
# RETIREMENT SAVINGS SIMULATOR (MANUAL CLI)
# ==========================================

# -----------------------------
# Savings simulator (fixed)
# -----------------------------
def nestEggFixed(salary, save, growthRate, years):

    fund_list = []
    annual_contribution = salary * (save / 100)
    current_fund = 0

    for year in range(years):

        growth_amount = current_fund * (growthRate / 100)
        current_fund = current_fund + growth_amount + annual_contribution
        fund_list.append(current_fund)

        print(f"Year {year + 1}: ${current_fund:.2f}")

    return fund_list


# -----------------------------
# Savings simulator (variable)
# -----------------------------
def nestEggVariable(salary, save, growthRates):

    fund_list = []
    annual_contribution = salary * (save / 100)
    current_fund = 0

    for i in range(len(growthRates)):

        current_growth_rate = growthRates[i]
        growth_amount = current_fund * (current_growth_rate / 100)

        current_fund = current_fund + growth_amount + annual_contribution
        fund_list.append(current_fund)

        print(
            f"Year {i + 1} | Growth Rate: {current_growth_rate}% "
            f"| Fund: ${current_fund:.2f}"
        )

    return fund_list


# -----------------------------
# Retirement withdrawal model
# -----------------------------
def postRetirement(savings, growthRates, expenses):

    fund_list = []
    current_fund = savings

    for i in range(len(growthRates)):

        current_growth_rate = growthRates[i]
        growth_amount = current_fund * (current_growth_rate / 100)

        fund_after_growth = current_fund + growth_amount
        fund_after_expenses = fund_after_growth - expenses

        print(
            f"Year {i + 1} | Growth: {current_growth_rate}% "
            f"| After Growth: ${fund_after_growth:.2f} "
            f"| After Expenses: ${fund_after_expenses:.2f}"
        )

        current_fund = fund_after_expenses
        fund_list.append(current_fund)

    return fund_list


# -----------------------------
# Binary Search Optimizer
# -----------------------------
def findMaxExpenses(
    salary,
    save,
    preRetireGrowthRates,
    postRetireGrowthRates,
    epsilon
):

    pre_retirement_savings_list = nestEggVariable(
        salary,
        save,
        preRetireGrowthRates
    )

    savings = pre_retirement_savings_list[-1]

    low = 0
    high = savings
    iteration = 1

    while True:

        mid = (low + high) / 2

        print("\n-------------------------")
        print(f"Trying Expense: ${mid:.2f}")

        post_retirement_result = postRetirement(
            savings,
            postRetireGrowthRates,
            mid
        )

        final_amount = post_retirement_result[-1]

        print(
            f"Iteration {iteration} "
            f"| Final Balance: ${final_amount:.2f}"
        )

        if abs(final_amount) < epsilon:
            return mid

        if final_amount > 0:
            low = mid
        else:
            high = mid

        iteration += 1


# -----------------------------
# Helper: Convert user input list
# -----------------------------
def get_rate_list():

    raw = input("Enter growth rates separated by commas: ")

    parts = raw.split(",")

    rates = []

    for item in parts:
        rates.append(float(item.strip()))

    return rates


# -----------------------------
# MENU
# -----------------------------
def menu():

    while True:

        print("\n================================")
        print(" RETIREMENT SAVINGS CLI SYSTEM ")
        print("================================")
        print("1. Savings Simulator (Fixed)")
        print("2. Savings Simulator (Variable)")
        print("3. Retirement Withdrawal")
        print("4. Find Max Retirement Expenses")
        print("5. Exit")
        print("================================")

        choice = input("Choose option: ")

        # -----------------------------
        # Option 1
        # -----------------------------
        if choice == "1":

            salary = float(input("Salary: "))
            save = float(input("Save %: "))
            growthRate = float(input("Growth Rate %: "))
            years = int(input("Years: "))

            result = nestEggFixed(
                salary,
                save,
                growthRate,
                years
            )

            print("Final Result:", result)

        # -----------------------------
        # Option 2
        # -----------------------------
        elif choice == "2":

            salary = float(input("Salary: "))
            save = float(input("Save %: "))
            growthRates = get_rate_list()

            result = nestEggVariable(
                salary,
                save,
                growthRates
            )

            print("Final Result:", result)

        # -----------------------------
        # Option 3
        # -----------------------------
        elif choice == "3":

            savings = float(input("Starting Savings: "))
            growthRates = get_rate_list()
            expenses = float(input("Yearly Expenses: "))

            result = postRetirement(
                savings,
                growthRates,
                expenses
            )

            print("Final Result:", result)

        # -----------------------------
        # Option 4
        # -----------------------------
        elif choice == "4":

            salary = float(input("Salary: "))
            save = float(input("Save %: "))

            print("\nPre-retirement growth rates")
            preRates = get_rate_list()

            print("\nPost-retirement growth rates")
            postRates = get_rate_list()

            epsilon = float(input("Accuracy (epsilon): "))

            result = findMaxExpenses(
                salary,
                save,
                preRates,
                postRates,
                epsilon
            )

            print("\n============================")
            print(f"Max Safe Annual Expenses: ${result:.2f}")
            print("============================")

        # -----------------------------
        # Exit
        # -----------------------------
        elif choice == "5":

            print("Goodbye.")
            break

        else:
            print("Invalid choice. Try again.")


# -----------------------------
# RUN PROGRAM
# -----------------------------
menu()