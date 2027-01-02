#Make a calculator that will tell the user how much money could have saved in years.


def moneycalculator():
    global x 
    global y
    global z
    x = moneyEarning - moneyConsuption
    y = x * 12
    z = y * moneyYears

print("Hello, wold you like to know how much money could you been saved?")

moneyEarning = (int)(input("How much money do you earn?"))
moneyConsuption = (int)(input("How much money do you use every month?"))
moneyYears = (int)(input("How many years?"))

moneycalculator()

print(f"This is how much money you could save {z}.")