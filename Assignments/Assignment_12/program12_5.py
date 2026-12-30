def Display(No):
    i = None

    for i in range(No , 0 , -1):
        print(i)

def main():
    Number = int(input("Enter a Number : "))

    Display(Number)

#main function
if __name__ == "__main__":
    main()