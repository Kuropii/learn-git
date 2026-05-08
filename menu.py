# Menu Ordering System with Looping (angelo branch)

def show_menu():
    print("\n=== Welcome to Mark's Diner ===")
    print("1. Pork Picadillo - ₱120")
    print("2. Chahan - ₱150")
    print("3. Pesto Pasta - ₱180")
    print("4. Exit")

def main():
    while True:  # loop until user exits
        show_menu()
        choice = input("Enter the number of your order: ")

        if choice == "1":
            print("You ordered Pork Picadillo. Total: ₱120")
        elif choice == "2":
            print("You ordered Chahan. Total: ₱150")
        elif choice == "3":
            print("You ordered Pesto Pasta. Total: ₱180")
        elif choice == "4":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
