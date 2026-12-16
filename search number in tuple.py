#4.4. Search for a Product in a Tuple
# Program to Search for a Product in a Tuple

products = ("Laptop", "Mouse", "Keyboard", "Monitor")

item = input("Enter product name: ")

if item in products:
    print("Product Found")
    print("Position:", products.index(item))
else:
    print("Product Not Found")
