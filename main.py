print("Welcome to Restaurant Management System")

print("1. Admin Login")
print("2. Staff Login")
print("3. Exit")

choice = input("Enter your choice: ")

if choice == "1":
    print("Welcome, Admin!")

elif choice == "2":
    print("Welcome, Staff!")

elif choice == "3":
    print("Thank you for visiting!")

else:
    print("Invalid choice. Please try again.")