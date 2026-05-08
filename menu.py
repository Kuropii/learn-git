# Menu Ordering System with Quantity (gemson branch)

def show_menu():
    print("=== Welcome to Mark's Diner ===")
    print("1. Pork Picadillo - ₱120")
    print("2. Chahan - ₱150")
    print("3. Pesto Pasta - ₱180")
    print("4. Exit")

def main():
    show_menu()
    choice = input("Enter the number of your order: ")

    if choice in ["1", "2", "3"]:
        qty = input("Enter quantity: ")
        try:
            qty = int(qty)
        except ValueError:
            print("Invalid quantity. Defaulting to 1.")
            qty = 1

        if choice == "1":
            price = 120
            item = "Pork Picadillo"
        elif choice == "2":
            price = 150
            item = "Chahan"
        else:
            price = 180
            item = "Pesto Pasta"

        total = price * qty
        print(f"You ordered {qty} {item}(s). Total: ₱{total}")

    elif choice == "4":
        print("Thank you! Goodbye.")
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
