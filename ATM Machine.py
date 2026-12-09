a=500
print("1 check balance ")
print("2 add balance ")
print("3 sub balance ")
print("4 Exit ")
check=int(input("Enter choose the number : "))
if check==1:
    print(a)
elif check==2:
    add=int(input("Enter your add balance :"))
    print(a+add)
elif check==3:
    sub=int(input("Enter your subtraction balace :"))
    print(a-sub)
elif check==4:
    print("Exit the program !")
