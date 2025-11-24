# ==============================================
#          GYM MEMBERSHIP BILLING SYSTEM
# ==============================================

menu = {
    "membership_plans": [
        ("basic_plan", 1000),
        ("premium_plan", 2000),
        ("vip_plan", 3500)
    ],
    "personal_training": [
        ("1_session", 300),
        ("5_sessions", 1200),
        ("10_sessions", 2200)
    ],
    "diet_plans": [
        ("basic_diet", 500),
        ("weight_loss_diet", 800),
        ("muscle_gain_diet", 1000)
    ],
    "supplements": [
        ("protein_powder", 1500),
        ("pre_workout", 1200),
        ("multivitamin", 600),
        ("creatine", 800)
    ]
}

while True:
    print("====================================")
    print("       WELCOME TO FIT & FIRM GYM")
    print("====================================")
    print("1. Purchase Gym Services")
    print("2. Exit")
    choice = input("Enter your choice: ")

    if choice != "1":
        print("Thank you for visiting Fit & Firm Gym!")
        break

    order = []

    # --- Select category ---
    while True:
        print("\nAvailable Categories:")
        print("1. Membership Plans")
        print("2. Personal Training")
        print("3. Diet Plans")
        print("4. Supplements")
        cat_choice = input("Enter your choice: ")

        if cat_choice == "1":
            category = "membership_plans"
        elif cat_choice == "2":
            category = "personal_training"
        elif cat_choice == "3":
            category = "diet_plans"
        elif cat_choice == "4":
            category = "supplements"
        else:
            print("Invalid choice! Please try again.")
            continue

        print(f"\nYou selected {category.replace('_', ' ').title()}:")
        items = menu[category]

        i = 1
        for item, price in items:
            print(i, ".", item.replace('_', ' ').title(), "₹", price)
            i += 1

        item_name = input("Enter item name you want to purchase: ").lower().replace(" ", "_")

        found = False
        for service, price in items:
            if service == item_name:
                qty = int(input("Enter quantity: "))
                order.append([service, price, qty])
                print(service.replace('_', ' ').title(), "x", qty, "added to your cart.")
                found = True
                break

        if not found:
            print("Item not found. Please try again.")

        again = input("Do you want to add more services? (yes/no): ").lower()
        if again != "yes":
            break

    # --- If nothing purchased ---
    if not order:
        print("No services purchased. Returning to main menu...")
        continue

    # --- Billing Section ---
    total = 0
    for service, price, qty in order:
        total += price * qty

    name = input("\nEnter your name: ")
    phone = input("Enter your contact number: ")

    print("\nPayment Options:")
    print("1. Cash")
    print("2. UPI")
    print("3. Card")
    pay = input("Enter your choice: ")

    if pay == "1":
        payment = "Cash"
        print("Please pay cash at the counter.")
    elif pay == "2":
        payment = "UPI"
        upi_id = input("Enter your UPI ID: ")
    elif pay == "3":
        payment = "Card"
        card_no = input("Enter last 4 digits of your card: ")
    else:
        payment = "Invalid Option"

    # --- Print Invoice ---
    print("\n========== GYM INVOICE ==========")
    print("====================================")
    print("           FIT & FIRM GYM")
    print("====================================")
    print("Customer Name:", name)
    print("Phone:", phone)
    print("Date: Today")
    print("------------------------------------")
    print("Service              Qty   Price   Total")
    print("------------------------------------")

    for service, price, qty in order:
        print(f"{service.replace('_',' ').title():20}{qty:5}{price:8}{price*qty:10}")

    print("------------------------------------")
    print(f"{'Total Amount:':30} ₹{total}")
    print("------------------------------------")
    print("Payment Mode:", payment)
    if pay == "2":
        print("UPI ID:", upi_id)
    elif pay == "3":
        print("Card No: ****", card_no)
    print("====================================")
    print("Thank you for choosing Fit & Firm Gym!")
    print("Stay healthy, stay strong! 💪")
    print("====================================")

    again = input("\nDo you want to purchase again? (yes/no): ").lower()
    if again != "yes":
        print("Thank you! Visit again soon!")
        break