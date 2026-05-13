def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def multi(a, b):
    return a * b

def div(a, b):
    return a / b


a, b = map(int, input("Enter 2 numbers: ").split())

print("\n1. addition")
print("2. subtraction")
print("3. multiplication")
print("4. divide")

choice = int(input("\nEnter the choice: "))

if choice == 1:
    print("\nThe addition is", add(a, b))

elif choice == 2:
    print("\nThe subtraction is", sub(a, b))

elif choice == 3:
    print("\nThe multiplication is", multi(a, b))

elif choice == 4:
    print("\nThe division is", div(a, b))

else:
    print("\nYour choice is invalid")