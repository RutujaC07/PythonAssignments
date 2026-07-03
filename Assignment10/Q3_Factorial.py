# Factorial of Numbers

def Factorial(no):
    N = no + 1
    Fact = 1

    for i in range(2, N):
        Fact = Fact * i

    return Fact

def main():
    num = int(input("Enter number: "))
    ret = Factorial(num)

    print(ret)

if __name__ == "__main__":
    main()