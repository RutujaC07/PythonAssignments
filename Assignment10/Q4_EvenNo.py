# Print all even nos till that no

def Even(no):

    for i in range(1, no+1):
        if (i % 2 == 0):
            print(i, end=" ")

def main():
    num = int(input("Enter number: "))
    Even(num)

if __name__ == "__main__":
    main()