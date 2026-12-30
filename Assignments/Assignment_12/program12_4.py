def Display(No):
    i = 1

    for i in range(1, No+1, 1):
        print(i)

def main():
    Number = int(input("Enter a Number : "))

    Display(Number)

#main function
if __name__ == "__main__":
    main()