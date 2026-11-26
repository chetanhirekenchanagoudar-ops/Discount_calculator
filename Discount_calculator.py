
# Discount Calculator

print("===== DISCOUNT CALCULATOR =====")

amount = float(input("Enter purchase amount: Rs. "))

if amount < 0:
    print("Invalid purchase amount!")

elif amount < 2000:
    discount_rate = 5

elif amount <= 5000:
    discount_rate = 10

else:
    discount_rate = 15

if amount >= 0:
    discount = amount * discount_rate / 100
    final_amount = amount - discount

    print("\n===== BILL DETAILS =====")
    print("Purchase Amount: Rs.", amount)
    print("Discount Rate:", discount_rate, "%")
    print("Discount Amount: Rs.", discount)
    print("Final Amount: Rs.", final_amount)
    print("========================")
