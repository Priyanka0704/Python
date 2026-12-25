#Check Prime Function
def isPrime(No):
    if No <= 1:
        return False
    
    for i in range(2, No):
        if No % i == 0:
            return False
    
    return True

#main function
def main():
    Number = int(input("Enter Number : "))
    
    bRet = isPrime(Number)

    if(bRet == True):
        print("Prime Number")
    else:
        print("Not a Prime")

#Starter
if __name__ == "__main__":
    main()


