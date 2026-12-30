def Table(No):
    i = 0

    for i in range(1, 11, 1):
        print(No*i)
        

def main():
    Number = int(input("Enter a Number : "))
    Table(Number)

if __name__ == "__main__":
    main()

