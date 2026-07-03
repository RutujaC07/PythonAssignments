# Print numbers

def PrintNum(no):
    N = no + 1

    for i in range(1, N):
            print(i, end=" ")

def main():
    num = int(input("Enter number: "))
    PrintNum(num)

if __name__ == "__main__":
    main()