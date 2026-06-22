# Write a program to display: DataType, Memory Address, Size in bytes
from sys import getsizeof
def main():
    print("Enter something: ")
    x = input()

    print("Type: ", type(x))
    print("Memory Address: ", id(x))
    print("Size in bytes ", getsizeof(x))

if __name__ == "__main__":
    main()