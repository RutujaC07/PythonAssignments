# Accepts no and checks if divisible by 3 and 5

def Divisible(no):
    return (no % 3 == 0 and no % 5 == 0)

def main():
    num = int(input("Enter number: "))

    ret = Divisible(num)

    if (ret == True):
        print("No is Divisible by 3 and 5")
    else:
        print("No is not Divisible")

if __name__ == "__main__":
    main()