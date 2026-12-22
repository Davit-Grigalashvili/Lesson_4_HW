#########################################
# task1
#########################################

# age = int(input("Enter your age: "))

# if age < 0:
#     print("Invalid age. Age cannot be negative.")
# else:
#     if age < 5:
#         price = 0
#     elif 5 <= age <= 12:
#         price = 8
#     elif 13 <= age <= 64:
#         price = 15
#     else:
#         price = 10
#     print(f"The ticket price is: ${price}.")

##########################################
# task2
##########################################

# cart_total = float(input("Enter cart total: $"))
# is_vip = input("Are you a VIP member? (yes/no): ").strip().lower() == "yes"
# is_guest = input("Are you a guest? (yes/no): ").strip().lower() == "yes"
# promo_code = input("Enter promo code (or press Enter to skip): ").strip() =="SAVE10"

# if cart_total >= 50 or is_vip:
#     print("You are eligible for free shipping.")
# else:
#     print("You are not eligible for free shipping.")

# if promo_code and not is_guest:
#     discount = cart_total * 0.10
#     print(f"You got 10% discount: -${discount:.2f}")
#     print(f"Total after discount: ${cart_total - discount:.2f}")
# else:
#     print("No discount applied.")
#     print(f"Total: ${cart_total:.2f}")

###########################################
# task3
###########################################


correct_pin_code = "5555"

balance = 1000.0

pin_code = input("Enter your PIN code: ")

if pin_code == correct_pin_code:
    print("pin code is correct")
    print(f"Your current balance is: ${balance:.2f}")

    requested_amount = float(input("Enter the amount to withdraw: "))
    if requested_amount <= 0:
        print("Invalid amount. Please enter a positive value.")

    elif requested_amount <= balance:
        balance -= requested_amount
        print(f"Withdrawal successful. Remaining balance: ${balance:.2f}")
    else:
        print("Amount of your balance is not enough.")
else:
    print("Incorrect PIN code. Access denied.")
