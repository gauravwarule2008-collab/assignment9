def ChkGreater(a,b):
    if(a>b):
        print(f"{a} is greater than {b}")
    else:
        print(f"{b} is greater than {a}")

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    Result = ChkGreater(a,b)
    print(Result)

if(__name__=="__main__"):
    main()