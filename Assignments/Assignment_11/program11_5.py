def ChkPalindrome(No):
    Sum = 0 
    RevNumber = 0

    while No != 0:
        Digit = No % 10

        RevNumber = RevNumber * 10 + Digit

        No = No // 10        

    return RevNumber


def main():
    Number = int(input("Enter Number : "))
    
    Ret = ChkPalindrome(Number)

    if(Ret == Number):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()