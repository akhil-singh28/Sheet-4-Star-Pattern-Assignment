n=int(input(""))
for i in range (1, n+1):
    print("*",end=" ")
print()
for i in range (1, n):
    for j in range (1, (n//2) +1):
        print("",end="")
    print("* *")
for i in range (1, n+1):
    print("*",end=" ")
print()