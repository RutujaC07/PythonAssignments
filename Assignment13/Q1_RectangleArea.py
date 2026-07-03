# Print area of rectangle

def RectArea(w, l):
    return w * l

def main():
    width = int(input("Enter width: "))
    length = int(input("Enter length: "))

    ret = RectArea(width, length)

    print(ret)

if __name__ == "__main__":
    main()