ticket_cost = int(input("Enter how much all the tickets cost in total: "))
people = int(input("Enter how many people there was: "))
result = 0
try:
    result = ticket_cost/people
except ZeroDivisionError:
    print("Error cant divide by zero")
    
print("one ticket cost {}".format(result))
    