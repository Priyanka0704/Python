def ChkVowel(ch):
    if(ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u" or
        ch == "A" or ch == "E" or ch == "I" or ch == "O" or ch == "U" ): 
        return True
    else: 
        return False


#main function
def main():
    ch = "\0"
    bRet = False

    ch = input("Enter Character : ")

    bRet = ChkVowel(ch)

    if(bRet == True):
        print("Vowel")
    else:
        print("Not Vowel")
    

#Starter
if __name__ == "__main__":
    main()

