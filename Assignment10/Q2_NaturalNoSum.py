# Sum of N natural Numbers

def SumOfNum(no):
    N = no + 1
    Sum = 0

    for i in range(1, N):
        Sum = Sum + i

    return Sum

def main():
    num = int(input("Enter number: "))
    ret = SumOfNum(num)

    print(ret)

if __name__ == "__main__":
    main()