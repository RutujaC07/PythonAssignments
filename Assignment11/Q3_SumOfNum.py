# Sum of Number

def SumNum(no):

    num = str(no)
    Sum = 0
    for i in num:
            Sum = Sum + int(i)

    return Sum

def main():
    num = int(input("Enter number: "))

    ret = SumNum(num)
    print(ret)

if __name__ == "__main__":
    main()