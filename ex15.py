
species = input("Enter your pet's species (Dog/Cat): ").strip().lower()
age = int(input("Enter your pet's age in years: "))
if species == "dog":
    if age < 2:
        print("Recommended food: Puppy food")
    elif age <= 7:
        print("Recommended food: Adult dog food")
    else:
        print("Recommended food: Senior dog food")
elif species == "cat":
    if age > 5:
        print("Recommended food: Senior cat food")
    else:
        print("Recommended food: Adult cat food")
        
else:
    print("Invalid species.")