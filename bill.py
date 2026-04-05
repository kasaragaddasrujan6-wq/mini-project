print("Bill Generator ")

while True:   
    total = 0
    while True:
        price = float(input("Enter item price: "))
        if price == 0:
            break
        
        total = total + price

    if total > 1000:
        discount = total * 0.10
    elif total > 500:
        discount = total * 0.05
    else:
        discount = 0

    final_bill = total - discount

    
    print("\nTotal Amount:", total)
    print("Discount:", discount)
    print("Final Bill:", final_bill)
    choice = input("\nDo you want to continue? yes/no: ").lower()

    if choice != "yes":
        print("Thank you! Visit again.")
        break
