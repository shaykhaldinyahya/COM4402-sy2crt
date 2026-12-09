total = 0

price = float(input("Enter item price: "))

while price != 0:
    total = total + price
    price = float(input("Enter item price: "))

if total > 100:
    total = total * 0.90

print("Final amount to pay: $", total)