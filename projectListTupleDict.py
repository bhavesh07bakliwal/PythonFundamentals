# Shopping Cart Management System

cart = []              # List to store cart items
categories = set()     # Set to store unique categories

def add_product():
    pid = int(input("Enter Product ID: "))
    pname = input("Enter Product Name: ")
    price = float(input("Enter Price: "))
    qty = int(input("Enter Quantity: "))
    category = input("Enter Category: ")

    product_basic = (pid, pname)  # Tuple

    product = {
        "basic": product_basic,
        "price": price,
        "quantity": qty,
        "category": category
    }

    cart.append(product)
    categories.add(category)

    print("Product Added to Cart\n")


def view_cart():
    if not cart:
        print("🛒 Cart is Empty\n")
        return

    print(" Cart Items:")
    for p in cart:
        pid, pname = p["basic"]
        print(f"ID: {pid}, Name: {pname}, Price: {p['price']}, Qty: {p['quantity']}, Category: {p['category']}")
    print()


def remove_product():
    pid = int(input("Enter Product ID to Remove: "))
    for p in cart:
        if p["basic"][0] == pid:
            cart.remove(p)
            print(" Product Removed Successfully\n")
            return
    print(" Product Not Found\n")


def total_bill():
    total = 0
    for p in cart:
        total += p["price"] * p["quantity"]
    print(f" Total Bill Amount: ₹{total}\n")


def show_categories():
    print(" Available Categories:")
    for c in categories:
        print(c)
    print()


while True:
    print("===== SHOPPING CART MENU =====")
    print("1. Add Product")
    print("2. View Cart")
    print("3. Remove Product")
    print("4. Show Total Bill")
    print("5. Show Categories")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_product()
    elif choice == 2:
        view_cart()
    elif choice == 3:
        remove_product()
    elif choice == 4:
        total_bill()
    elif choice == 5:
        show_categories()
    elif choice == 6:
        print(" Thank you for shopping!")
        break
    else:
        print("Invalid Choice\n")