
def add_item(cart, name, price, qty=1):
    cart.append({"name": name, "price": price, "qty": qty})


def add_many_items(cart, *items):
    for item in items:
        add_item(cart, *item)


def update_item(cart, name, **changes):
    for item in cart:
        if item["name"] == name:
            item.update(changes)
            return


def make_receipt(cart, discount=0):
    total = sum(item["price"] * item["qty"] for item in cart)
    result = total - total * discount / 100

    receipt = ""
    for item in cart:
        receipt += f'{item["name"]:<12} {item["qty"]} x {item["price"]:.2f}\n'

    receipt += f"\nСумма: {total:.2f}"
    receipt += f"\nСкидка: {discount}%"
    receipt += f"\nИтого: {result:.2f}"

    return receipt


cart = []

add_item(cart, "Хлеб", 45.0)
add_item(cart, "Молоко", 89.9, qty=2)
add_item(cart, "Сыр", 350.0)

print(make_receipt(cart, discount=10))
