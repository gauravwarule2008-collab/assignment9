def checker(n):
    if(n%3==0 and n%5==0):
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

def main():
    n = int(input("Enter the number : "))
    checker(n)

if(__name__=="__main__"):
    main()