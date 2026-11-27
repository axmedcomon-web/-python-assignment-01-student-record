print("=" * 58)
print("      PERSONAL BUDGET AND SHOPPING CALCULATOR")
print("=" * 58)

print("\nTHE THREE ITEMS")

item1_name = input("Name of item 1: ")
item1_price = float(input(f"  Price of {item1_name}: "))
item1_qty = int(input(f"  How many {item1_name}: "))
item1_total = item1_price * item1_qty

item2_name = input("Name of item 2: ")
item2_price = float(input(f"  Price of {item2_name}: "))
item2_qty = int(input(f"  How many {item2_name}: "))
item2_total = item2_price * item2_qty

item3_name = input("Name of item 3: ")
item3_price = float(input(f"  Price of {item3_name}: "))
item3_qty = int(input(f"  How many {item3_name}: "))
item3_total = item3_price * item3_qty

print("\n totals:")
print(f"  {item1_name}: {item1_qty} x {item1_price:.2f} = {item1_total:.2f}")
print(f"  {item2_name}: {item2_qty} x {item2_price:.2f} = {item2_total:.2f}")
print(f"  {item3_name}: {item3_qty} x {item3_price:.2f} = {item3_total:.2f}")

grand_total = 0.0
grand_total += item1_total 
grand_total += item2_total
grand_total += item3_total

print(f"\nGrand total (before discount): {grand_total:.2f}")

total_items = item1_qty + item2_qty + item3_qty

print("\nSHARING ITEMS")

share_name = input("Which item do you want to share? ")
share_qty = int(input(f"How many {share_name} do you have? "))
share_people = int(input("How many people will share them? "))

if share_people > 0:
    each_person = share_qty // share_people 
    left_over = share_qty % share_people  
    print(f"Each person gets {each_person} {share_name}.")
    print(f"{left_over} {share_name} left over.")
else:
    each_person = 0
    left_over = share_qty
    print("You need at least 1 person to share with!")

print("\n--- TASK 3: DISCOUNT ---")

discount_percent = float(input("Discount percentage (type 10 for 10%): "))

discount_amount = grand_total * (discount_percent / 100)
final_price = grand_total - discount_amount

print(f"Discount {discount_percent}% = {discount_amount:.2f}")
print(f"Price after discount = {final_price:.2f}")

print("\n--- TASK 4: DOES IT FIT YOUR BUDGET? ---")

budget = float(input("What is your budget? "))

print(f"Is the price below your budget?    {final_price < budget}")
print(f"Is the price equal to your budget? {final_price == budget}")
print(f"Is the price above your budget?    {final_price > budget}")

if final_price < budget:
    print("Result: The shopping is BELOW your budget.")
elif final_price == budget:
    print("Result: The shopping is EXACTLY your budget.")
else:
    print("Result: The shopping is ABOVE your budget.")

print("\n--- TASK 5: SMART CHECKS ---")

enough_money = (budget >= final_price) and (final_price > 0)

big_order = (grand_total >= 500) or (total_items >= 10)

free_delivery = not big_order

print(f"Can you afford everything?              {enough_money}")
print(f"Is this a big order (500+ or 10+ items)? {big_order}")
print(f"Is delivery free (not a big order)?      {free_delivery}")

if not enough_money:
    short = final_price - budget
    print(f"Sorry! You are short by {short:.2f}.")
else:
    print("Great! You have enough money.")

remaining = budget
remaining -= final_price 
print(f"\nMoney left after shopping: {remaining:.2f}")

if remaining < 0:
    print("That number is negative, which means you are over budget.")

print("\n" + "=" * 58)
print("        RECEIPT")
print("=" * 58)
print(f"1) {item1_name} : {item1_qty} x {item1_price:.2f} = {item1_total:.2f}")
print(f"2) {item2_name} : {item2_qty} x {item2_price:.2f} = {item2_total:.2f}")
print(f"3) {item3_name} : {item3_qty} x {item3_price:.2f} = {item3_total:.2f}")
print("-" * 58)
print(f"Grand total       : {grand_total:.2f}")
print(f"Discount {discount_percent}%     : -{discount_amount:.2f}")
print(f"Final price       : {final_price:.2f}")
print(f"Budget            : {budget:.2f}")
print(f"Money left        : {remaining:.2f}")
print(f"Shared {share_name}  : {each_person} each, {left_over} left over")
print("=" * 58)
print("Thank you for shopping!")