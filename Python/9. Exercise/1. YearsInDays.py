# Ask the user their age in years and convert it to days and see how many days they have lived.


print("Hello, i guess you wanna know how many days you have lived.")

user_name = input("What your name?")
user_age = input("What your age ?")


years_days = int(user_age) * 365


print(f"{user_name} you lived {years_days} days!")
print("Congratulation!")