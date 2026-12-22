def cube(n):
    return n*n*n

def main():
    n = int(input("Enter the number : "))
    Result = cube(n)
    print("Cube of the given number is : ",Result)

if(__name__=="__main__"):
    main()