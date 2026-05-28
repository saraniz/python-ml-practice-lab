menu = dict(
    Burger=100,
    Buns=50,
    Noodles=10,
    FiredRice=200,
    Roti=50,
    Hoppers=30,
    Tea=10,
    Coffee=20,
    Juice=30
)

def get_items():

    print("Menu items for today:", menu)
    print("Enter the items you want to order (type 'done' to finish):")

    user_order = []

    while True:

        userinput = input("Enter item: ")

        if userinput.lower() == 'done':
            break

        if userinput in menu:

            quantity = int(input(f"Enter quantity for {userinput}: "))

            user_order.append((userinput, quantity))

        else:
            print("Item not found in menu. Please try again.")

    return user_order


def calculate_bill(order):

    total_bill = 0

    # Calculate subtotal
    for items, quantity in order:

        total_bill += menu[items] * quantity

    print("Subtotal:", total_bill)

    # Add tax
    tax = total_bill * 0.10

    total_bill += tax

    print("Tax:", tax)

    # Apply discount
    if total_bill >= 1000:

        discount = total_bill * 0.10

        total_bill -= discount

        print("Discount:", discount)

    print("Final bill:", total_bill)


def main():

    userorder = get_items()

    calculate_bill(userorder)


main()