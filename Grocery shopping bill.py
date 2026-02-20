# Entering the price of items
price1 = float(input("Enter price of item 1: "))
price2 = float(input("Enter price of item 2: "))
price3 = float(input("Enter price of item 3: "))

# Calculate total cost
total = price1 + price2 + price3

# Initialize discount
discount=0

# Apply 10% discount if total exceeds $50
if total > 50:
    discount = total * 0.10

# Calculate final payable amount
final_amount = total - discount

# Display results
print("\n--- Grocery Bill Summary ---")
print("Original Total: $", total)
print("Discount Applied: $", discount)
print("Final Payable Amount: $", final_amount)
