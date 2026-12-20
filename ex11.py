matric = float(input("Enter Matric percentage: "))
inter = float(input("Enter Inter percentage: "))
entry_test = float(input("Enter Entry test marks: "))

if (matric >= 60 and inter >= 50) or entry_test >= 70:
    print("Eligible")
else:
    print("Not eligible")