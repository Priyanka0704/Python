def PerfectNumber(No):
    i = 0
    Sum = 0

    for i in range(1, No, 1):
        if No % i == 0: 
            Sum = Sum + i
        
    return Sum

def main():
    Number = int(input("Enter a Number : "))
    Ret = 0
    PI = 3.14

    Ret = PerfectNumber(Number);

    if(Ret == Number):
        print("Perfect Number")
    else: 
        print("Not a Perfect Number")



if __name__ == "__main__":
    main()