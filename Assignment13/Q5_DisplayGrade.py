# Display Grade

def DisplayGrade(no):
    grade = ""
    if (no >= 75):
        grade = "Distinction"
    elif (no >= 60):
        grade = "First Class"
    elif (no >= 50):
        grade = "Second Class"
    else:
        grade = "Fail"

    return grade

def main():
    num = int(input("Enter number: "))
    ret = DisplayGrade(num)

    print(ret)

if __name__ == "__main__":
    main()