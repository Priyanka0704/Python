def Display(No):
    if(No < 0):
        print("Negative Number")
    elif(No > 0):
        print("Positive Number")
    else:
        print("Zero")


def main():
    Number = int(input("Enter a Number : "))
    Display(Number)

if __name__ == "__main__":
    main()