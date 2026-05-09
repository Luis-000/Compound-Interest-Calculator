#Python Compound Interest Calculator
#   A = P * (1 + (r/n)^t
#   
#   A -> Final Amount
#   P -> Initial Principal Balance
#   r -> interest rate
#   t -> number of time periods elapsed

principal = 0
rate = 0
time = 0

while principal <= 0:
    principal = float(input("Enter the Principal Amount: "))
    if principal <= 0:
        print("Principal can't be less than or equal to 0")

while rate <= 0:
    rate = float(input("Enter the Interest Rate: "))
    if rate <= 0:
        print("Interest Rate can't be less than or equal to 0")

while time <= 0:
    time = int(input("Enter the Time in years: "))
    if time <= 0:
        print("time can't be less than or equal to 0")


total = principal * pow((1 + rate/100), time)

print(f"Balance after {time} Year/s: ${total:.2f}")