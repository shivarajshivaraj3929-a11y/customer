
products = ["Shoes", "Clothes", "Smartphone", "Smart Watch", "Bluetooth Speaker"]
prices = []

total = 0

for product in products:
    price = float(input("Enter price of " + product + ": "))
    prices.append(price)
    total = total + price

print("\nCustomer Purchase Details")

for i in range(len(products)):
    print(products[i], ":", prices[i])

print("Total Purchase Amount:", total)
