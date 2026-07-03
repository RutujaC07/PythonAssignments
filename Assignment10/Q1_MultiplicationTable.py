# Print multiplication table of that number

def MultiTable(no):
    for i in range(1,11):
        res = no * i
        print(res, end=" ")

def main():
    num = int(input("Enter number: "))
    MultiTable(num)

if __name__ == "__main__":
    main()