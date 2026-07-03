# Print count of Digit

def Count(no):

    num = str(no)
    return len(num)

def main():
    num = int(input("Enter number: "))

    ret = Count(num)
    print(ret)

if __name__ == "__main__":
    main()