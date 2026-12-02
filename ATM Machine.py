paise=1000
one=print(" 1 Balance check karo")
two=print(" 2 Balance add karo")
three=print(" 3 Balance nekalo")
four=print("Balance bahir nekalo")

usercheck=int(input("Enter your Balances : "))
if(usercheck==1):
    print(f"Your Balance is {paise}")


if(usercheck==2):
    useradd=int(input("Enter your add Balances"))
    print(f"You and paise :{paise+useradd}")


if(usercheck==3): 
    usersubtracion=int(input("Enter your subtraction Balance : "))
    print(f"yane balance fusat ha :{paise-usersubtracion},{paise}")
    
