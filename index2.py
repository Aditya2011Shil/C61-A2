def setornotset(number,n):
    if number&(n<<(n-1)):
        print("SET")
    else:
        print("Not SET.")

number=int(input("Please enter a number: "))
n=int(input("Enter bit number: "))
setornotset(number,n)