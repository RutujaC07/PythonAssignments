# Print all odd nos till that no

def Odd(no):

    for i in range(1, no+1):
        if (i % 2 != 0):
            print(i, end=" ")

def main():
    num = int(input("Enter number: "))
    Odd(num)

if __name__ == "__main__":
    main()