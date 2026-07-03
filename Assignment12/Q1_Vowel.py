# Check if character is vowels or consonants

def ChkVowels(ch):
    return (ch == 'a' or ch == 'e' or ch == 'i'or ch == 'o' or ch == 'u' or ch == 'A' or ch == 'E' or ch == 'I'or ch == 'O' or ch == 'U')

def main():
    Char = input("Enter character: ")
    ret = ChkVowels(Char)

    if (ret == True):
        print("Vowels")
    else:
        print("Consonants")

if __name__ == "__main__":
    main()