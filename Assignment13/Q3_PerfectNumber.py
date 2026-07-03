def IsPerfectNo(no):
    Sum = 0
    for i in range(1, no):
        if (no % i == 0):
            Sum = Sum + i

    return Sum

def main():
    num = int(input("Enter number: "))

    ret = IsPerfectNo(num)

    if (ret == num):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()