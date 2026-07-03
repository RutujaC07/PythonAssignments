# Reverse of number

def Reverse(lst):
    rev = []
    no = len(lst)
    for i in range(0, no):
        no = no - 1
        rev.append(lst[no])

    return rev

def main():
    num = list(input("Enter number: "))

    ret = "".join(Reverse(num))
    revNumber = int(ret)

    print(revNumber)

if __name__ == "__main__":
    main()