def MultFactorial(No):
    Mult = 1
    i = 0

    for i  in range(1, No+1, 1):
        Mult = Mult * i

    return Mult 
    

def main():
    Number = int(input("Enter a Number : "))
    Ret = 0

    Ret = MultFactorial(Number)
    print("Multiplication of Numbers Factorial : ", Ret)

    

if __name__ == "__main__":
    main()
