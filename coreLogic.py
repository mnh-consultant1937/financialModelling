# Savings simulator (fixed)
def nestEggFixed(salary, save, growthRate, years):
    
    # Step 1: Create an empty list to store results
    fund_list = []
    
    # Step 2: Calculate how much money you save each year
    # save is a percentage, so convert to decimal
    annual_contribution = salary * (save / 100)
    
    # Step 3: Initialize current fund value
    current_fund = 0
    
    # Step 4: Loop through each year
    for year in range(years):
        
        # Step 5: Calculate growth on current fund
        growth_amount = current_fund * (growthRate / 100)
        
        # Step 6: Add growth + contribution
        current_fund = current_fund + growth_amount + annual_contribution
        
        # Step 7: Store this year's result
        fund_list.append(current_fund)

        print(f"Year {year + 1}: {int(current_fund)}")
        # print("Year", year + 1, ":", current_fund)
      
    # Step 8: Return the full list
    return fund_list

# salary = 100000
# save = 10
# growthRate = 5
# years = 3

# def testNestEggFixed():
#     result = nestEggFixed(100000, 10, 5, 3)
#     print("Test Result:", result)
# testNestEggFixed()

# result = nestEggFixed(100000, 10, 5, 3)
# print("Test Result:", result)


# Savings simulator (variable)
def nestEggVariable(salary, save, growthRates):
    
    # Step 1: Create an empty list
    fund_list = []
    
    # Step 2: Calculate annual contribution
    annual_contribution = salary * (save / 100)
    
    # Step 3: Initialize fund
    current_fund = 0
    
    # Step 4: Loop through each year's growth rate
    for i in range(len(growthRates)):
        
        # Step 5: Get this year's growth rate
        current_growth_rate = growthRates[i]
        
        # Step 6: Calculate growth
        growth_amount = current_fund * (current_growth_rate / 100)
        
        # Step 7: Update fund
        current_fund = current_fund + growth_amount + annual_contribution
        
        # Step 8: Store result
        fund_list.append(current_fund)

        # print(f"Year {i + 1}: {int(current_fund)}")
        print(f"Year {i + 1} | Grpwth Rate: {current_growth_rate}% | Fund: {int(current_fund)}") 
        # print(f"Year {i+1} | Growth Rate: {current_growth_rate}% | Fund: {current_fund:.2f}")
        # print(
        #     "Year", i + 1,
        #     "| Growth Rate:", current_growth_rate, "%",
        #     "| Fund:", current_fund
        # )
  
    # Step 9: Return results
    return fund_list

# salary = 100000
# save = 10
# growthRates = [3, 4, 5]


# def testNestEggVariable():
#     result = nestEggVariable(100000, 10, [3, 4, 5])
#     print("Test Result:", result)
# testNestEggVariable()


# result = nestEggVariable(100000, 10, [3, 4, 5])
# print("Test Result:", result)


# Retirement withdrawal model
def postRetirement(savings, growthRates, expenses):
    
    # Step 1: Create list to store yearly results
    fund_list = []
    
    # Step 2: Start with initial savings
    current_fund = savings
    
    # Step 3: Loop through each year's growth rate
    for i in range(len(growthRates)):
        
        # Step 4: Get current growth rate
        current_growth_rate = growthRates[i]
        
        # Step 5: Calculate growth
        growth_amount = current_fund * (current_growth_rate / 100)
        
        # Step 6: Apply growth
        fund_after_growth = current_fund + growth_amount
        
        # Step 7: Subtract expenses
        fund_after_expenses = fund_after_growth - expenses
        
        # Step 8: Print detailed info
        print(
            "Year", i + 1,
            "| Growth:", current_growth_rate, "%",
            "| Fund after growth:", fund_after_growth,
            "| After expenses:", fund_after_expenses
        )
        
        # Step 9: Update current fund
        current_fund = fund_after_expenses
        
        # Step 10: Store result
        fund_list.append(current_fund)
    
    # Step 11: Return list
    return fund_list

# savings = 100000
# growthRates = [5, 5, 5]
# expenses = 30000

# def testPostRetirement():
#     result = postRetirement(100000, [5, 5, 5], 30000)
#     print("Test Result:", result)
# testPostRetirement()



# Optimization algorithm (binary search)
def findMaxExpenses(salary, save, preRetireGrowthRates, postRetireGrowthRates, epsilon):
    
    # Step 1: Calculate savings at retirement
    pre_retirement_savings_list = nestEggVariable(salary, save, preRetireGrowthRates)
    
    # Step 2: Get final savings
    savings = pre_retirement_savings_list[-1]
    
    # Step 3: Initialize bounds
    low = 0
    high = savings
    
    # Step 4: Initialize iteration counter
    iteration = 1
    
    # Step 5: Start binary search loop
    while True:
        
        # Step 6: Calculate midpoint
        mid = (low + high) / 2
        
        # Step 7: Simulate retirement
        post_retirement_result = postRetirement(savings, postRetireGrowthRates, mid)
        
        # Step 8: Get final amount
        final_amount = post_retirement_result[-1]
        
        # Step 9: Print iteration details
        print(
            "Iteration", iteration,
            "| Trying:", mid,
            "| Final:", final_amount
        )
        
        # Step 10: Check stopping condition
        if abs(final_amount) < epsilon:
            return mid
        
        # Step 11: Adjust bounds
        
        if final_amount > 0:
            # Still money left → increase spending
            low = mid
        else:
            # Overspent → decrease spending
            high = mid
        
        # Step 12: Increment iteration counter
        iteration = iteration + 1


# savings = 100000
# mid = 50000
# mid = 25000
# mid = 37500
# final ≈ 0

salary = 100000
save = 10
preRates = [3, 4, 5, 0, 3]
postRates = [5, 4, 3, 2, 1]

epsilon = 0.01

result = findMaxExpenses(salary, save, preRates, postRates, epsilon)

print("Max Expenses:", result)




# Convert this into a Node.js MVC web app
# Turn this into a real web app:
# -Input form
# -Graph output
# -Expense calculator

# Add graphs (matplotlib) in Python
# Turn this into a portfolio project (with UI + explanations)
# Practice more binary search problems (very important skill)







