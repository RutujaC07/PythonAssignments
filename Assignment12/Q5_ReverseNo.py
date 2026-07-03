# Print reverse numbers

def PrintNum(no):
    rev = 1

    for i in range(0, no):
        print(no, end=" ")
        no = no - rev

def main():
    num = int(input("Enter number: "))
    PrintNum(num)

if __name__ == "__main__":
    main()