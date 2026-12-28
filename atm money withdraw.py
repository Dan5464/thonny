
money = int(input("Enter how much money you want to take out: "))
def withdraw(amount):
    if amount < 0:
        raise ValueError("amount cannont be negative")
    print("The amount you want to take out is {} ".format(money))
try:
    withdraw(money)
except ValueError as e:
    print("error: {}".format(e))
    
    