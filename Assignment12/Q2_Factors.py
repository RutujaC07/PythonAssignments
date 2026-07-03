# Factors of number

def Factors(no):
    N = no + 1

    for i in range(1, N):
        if (no % i == 0):
            print(i, end=" ")

def main():
    num = int(input("Enter number: "))
    Factors(num)

if __name__ == "__main__":
    main()