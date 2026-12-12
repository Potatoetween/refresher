print ("Star pattern\n")
n =int(input("Enter number of rows:"))
for i in range(1, n+1):
    for j in range(i):
        print("*", end="")
    print()

#interveted star Pattern
print("interverted star pattern \n")
for i in range (n+1,1, -1):
    for J in range(i, 1, -1):
        print("*",end="")
    print()
    