
amount = float(input("Enter purchase amount: "))

if amount < 2000:
    discount = amount * 0.05
elif amount <= 5000:
    discount = amount * 0.10
else:
    discount = amount * 0.15

discounted_amount = amount - discount
gst = discounted_amount * 0.05
final_amount = discounted_amount + gst

print("\nPurchase Amount: Rs.", amount)
print("Discount: Rs.", discount)
print("Amount after discount: Rs.", discounted_amount)
print("GST (5%): Rs.", gst)
print("Final Amount: Rs.", final_amount)
