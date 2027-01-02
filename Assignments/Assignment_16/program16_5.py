def Display(No):
   i = 0

   for i in range(No, 0 , -1):
    print(i, end = " ")


def main():
    Number = int(input("Enter a Number : "))
    Display(Number)

if __name__ == "__main__":
    main()