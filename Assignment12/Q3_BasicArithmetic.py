# Addition, Substraction, Multiplication, Division

def Addition(no1, no2):
    return no1 + no2

def Subtract(no1, no2):
    return no1 - no2

def Multiply(no1, no2):
    return no1 * no2

def Division(no1, no2):
    return no1 / no2

def main():
    a = int(input("Enter number 1:"))
    b = int(input("Enter number 2:"))

    print("Addition: ", Addition(a, b))
    print("Multiplication: ", Multiply(a, b))
    print("Subtraction: ", Subtract(a, b))
    print("Division: ", Division(a, b))

if __name__ == "__main__":
    main()