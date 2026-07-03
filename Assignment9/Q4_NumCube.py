# Cube() - Accept no and prints cube of number

def Cube(no):
    return no * no * no         # alternate way Exponential operator no ** 3

def main():
    num = int(input("Enter number: "))

    ret = Cube(num)

    print("Cube of number is: ", ret)

if __name__ == "__main__":
    main()