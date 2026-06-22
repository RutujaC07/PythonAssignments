# Write a program to display: DataType, Memory Address, Size in bytes
from sys import getsizeof

def mul(no1, no2):
    Ans = no1 * no2
    return Ans

def main():
    print("Enter no1: ")
    x = int(input())
    print("Enter no2: ")
    y = int(input())

    ret = mul(x, y)
    print("Multiplication: ", ret)

if __name__ == "__main__":
    main()