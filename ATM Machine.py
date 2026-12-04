a=500
print("1 check balance ")
print("2 add balance ")
print("3 sub balance ")
check=int(input("Enter choose the number : "))
for i in range(4):
 if check==1:
    print(a)
 elif check==2:
    add=int(input("Enter your add balance :"))
    print(a+add)
 elif check==3:
    sub=int(input("Enter your subtraction balace :"))
    print(a-sub)