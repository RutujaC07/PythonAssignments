# Palindrome check

def Reverse(lst):
    rev = []
    no = len(lst)
    for i in range(0, no):
        no = no - 1
        rev.append(lst[no])

    return rev

def Palindrome(num):

    List = list(str(num))
    ret = "".join(Reverse(List))
    revNumber = int(ret)

    return (num == revNumber)


def main():
    num = int(input("Enter number: "))
    ans = Palindrome(num)
    
    if (ans == True):
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()