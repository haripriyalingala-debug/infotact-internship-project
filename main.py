# FinOpsFlow - Cloud Cost Intelligence Engine

cloud_services = [
    {"service": "AWS EC2", "cost": 4500},
    {"service": "AWS S3", "cost": 1200},
    {"service": "Azure Database", "cost": 3000},
    {"service": "Google Cloud", "cost": 2500}
]

print("================================")
print("       FINOPSFLOW SYSTEM")
print("================================")

total_cost = 0

print("\nCloud Service Expenses:")

for service in cloud_services:
    print(service["service"], "- Rs.", service["cost"])
    total_cost += service["cost"]

print("\nTotal Cloud Expense: Rs.", total_cost)

print("\nCost Analysis:")
average_cost = total_cost / len(cloud_services)

print("Average Service Cost: Rs.", average_cost)

print("\nFinOpsFlow analysis completed!")


# Cloud Cost Optimization Recommendations

print("\n===== COST OPTIMIZATION =====")

for service in cloud_services:

    if service["cost"] > 3000:
        print(service["service"],
              ": High expense! Consider optimization.")

    elif service["cost"] > 2000:
        print(service["service"],
              ": Moderate expense. Monitor usage.")

    else:
        print(service["service"],
              ": Expense is under control.")

print("\nOptimization analysis completed!")

# Monthly Cloud Expense Analysis

monthly_expenses = {
    "January": 8500,
    "February": 9200,
    "March": 11200,
    "April": 9800
}

print("\n===== MONTHLY EXPENSE ANALYSIS =====")

for month, expense in monthly_expenses.items():
    print(month, ": Rs.", expense)

highest_month = max(monthly_expenses, key=monthly_expenses.get)
lowest_month = min(monthly_expenses, key=monthly_expenses.get)

print("\nHighest Expense Month:", highest_month)
print("Lowest Expense Month:", lowest_month)

print("\nMonthly analysis completed!")
 # FinOpsFlow Visual Dashboard

import matplotlib.pyplot as plt

# Cloud service data
services = [item["service"] for item in cloud_services]
costs = [item["cost"] for item in cloud_services]

# Monthly expense data
months = list(monthly_expenses.keys())
expenses = list(monthly_expenses.values())

# Create dashboard
plt.figure(figsize=(12, 5))

# Cloud service chart
plt.subplot(1, 2, 1)
plt.bar(services, costs)
plt.title("Cloud Service Expenses")
plt.xlabel("Services")
plt.ylabel("Cost (Rs.)")
plt.xticks(rotation=45)

# Monthly expense chart
plt.subplot(1, 2, 2)
plt.plot(months, expenses, marker="o")
plt.title("Monthly Cloud Expenses")
plt.xlabel("Month")
plt.ylabel("Cost (Rs.)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

print("\nFinOpsFlow Dashboard Generated!")

# Cloud Budget Monitoring System

monthly_budget = 10000

print("\n===== CLOUD BUDGET MONITORING =====")

print("Monthly Cloud Budget: Rs.", monthly_budget)

for month, expense in monthly_expenses.items():

    if expense > monthly_budget:
        print(month, ": Budget Exceeded by Rs.",
              expense - monthly_budget)

    else:
        print(month, ": Within Budget. Remaining Rs.",
              monthly_budget - expense)

print("\nBudget monitoring completed!")


# Cloud Cost Forecasting

print("\n===== CLOUD COST FORECASTING =====")

expense_values = list(monthly_expenses.values())

average_increase = (
    expense_values[-1] - expense_values[0]
) / (len(expense_values) - 1)

next_month_forecast = (
    expense_values[-1] + average_increase
)

print("Average Monthly Increase: Rs.",
      round(average_increase, 2))

print("Predicted May Expense: Rs.",
      round(next_month_forecast, 2))

print("\nCloud cost forecasting completed!")

# Cloud Expense Report Generation

print("\n===== CLOUD EXPENSE REPORT =====")

highest_service = max(
    cloud_services, key=lambda x: x["cost"]
)

lowest_service = min(
    cloud_services, key=lambda x: x["cost"]
)

print("Total Cloud Expense: Rs.", total_cost)

print("Highest Cost Service:",
      highest_service["service"],
      "- Rs.", highest_service["cost"])

print("Lowest Cost Service:",
      lowest_service["service"],
      "- Rs.", lowest_service["cost"])

print("Number of Cloud Services:",
      len(cloud_services))

print("Monthly Budget: Rs.", monthly_budget)

print("\n===== REPORT COMPLETED =====")
