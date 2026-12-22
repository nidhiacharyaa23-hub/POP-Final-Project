print("   RESTAURANT MANAGEMENT SYSTEM")

print("\nWelcome to our Restaurant!")

print("\nMain Menu")
print("1. Admin Login")
print("2. Staff Login")
print("3. View Food Menu")
print("4. View Restaurant Details")
print("5. Exit")

choice = input("\nEnter your choice: ")

if choice == "1":
    print("\nAdmin login selected.")
    print("Welcome to the Admin Section.")

elif choice == "2":
    print("\nStaff login selected.")
    print("Welcome to the Staff Section.")

elif choice == "3":
    print("\nFood Menu")
    print("1. Burger - Rs. 450")
    print("2. Pizza - Rs. 700")
    print("3. Momo - Rs. 250")
    print("4. Chowmein - Rs. 280")

elif choice == "4":
    print("\nRestaurant Details")
    print("Name: Food Corner")
    print("Opening Hours: 10 AM - 10 PM")
    print("Services: Dine-in and Takeaway")

elif choice == "5":
    print("\nThank you for visiting our restaurant!")

else:
    print("\nInvalid choice. Please try again.")