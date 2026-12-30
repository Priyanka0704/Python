def Factorial(No):
    i = 1
    print("Factors of Numbers : ")

    for i in range(1, No+1):
        if(No % i == 0):
            print(i)

#main function
def main():
    Number = int(input("Enter a Number : "))
    Factorial(Number);

#Starter
if __name__ == "__main__":
    main()
