
balance = float(input("Enter your balance: Rs "))
price = float(input("Enter package price: Rs "))

if balance >= price:
    remaining = balance - price
    print("Package activated")
    print("Remaining balance: Rs", remaining)

else:
    needed = price - balance
    print("Insufficient balance, need Rs", needed, "more")
