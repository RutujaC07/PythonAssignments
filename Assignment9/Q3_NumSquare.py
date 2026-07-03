# Square() - Accept no and prints square of number

def Square(no):
    return no * no

def main():
    num = int(input("Enter number: "))

    ret = Square(num)

    print("Square of number is: ", ret)

if __name__ == "__main__":
    main()