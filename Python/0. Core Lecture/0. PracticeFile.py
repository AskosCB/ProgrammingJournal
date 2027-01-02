

user_name = "Peter"
user_password = "LogicalNumbers21@"

user_name_input = input("Enter username:")
user_password_input = input("Enter password:")

while user_name_input != user_name or user_password_input != user_password:
    print("Your account was not recognized, please try again")
    user_name_input = input("Enter username:")
    user_password_input = input("Enter password:")
else:
    print(f"Your acces is granted, welcome back {user_name}")