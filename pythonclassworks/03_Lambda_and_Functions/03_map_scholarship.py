# 03 map scholarship
# Apply a short anonymous function to the supplied values.

price=float(input("enter product price"))
discount=float(input("enter discount percentage"))

final_price=lambda p,d: p-(p*d/100)

print("final price:",final_price(price,discount))
