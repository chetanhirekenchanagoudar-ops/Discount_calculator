
# Discount Calculator with GST

print("===== DISCOUNT CALCULATOR =====")

amount = float(input("Enter purchase amount: Rs. "))

if amount < 0:
    print("Invalid purchase amount!")

else:
    if amount < 2000:
        discount_rate = 5
    elif amount <= 5000:
        discount_rate = 10
    else:
        discount_rate = 15

    discount = amount * discount_rate / 100

    # Apply discount first
    discounted_amount = amount - discount

    # Calculate GST on discounted amount
    gst = discounted_amount * 5 / 100

    # Calculate final amount
    final_amount = discounted_amount + gst

    print("\n===== BILL DETAILS =====")
    print("Purchase Amount: Rs.", amount)
    print("Discount Rate:", discount_rate, "%")
    print("Discount Amount: Rs.", discount)
    print("Amount After Discount: Rs.", discounted_amount)
    print("GST (5%): Rs.", gst)
    print("Final Amount: Rs.", final_amount)
    print("========================")
