# ChkGreater() - Accepts 2 nos and prints the greater number

def ChkGreater(no1, no2):
    if no1 > no2:
        return no1
    else:
        return no2

def main():
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    ret = ChkGreater(num1, num2)

    print(ret, "is greater number")

if __name__ == "__main__":
    main()