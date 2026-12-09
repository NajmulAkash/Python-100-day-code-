## User ka Store Data
users={
    "Najmul Akash":{"pin":1234,"Balance":5000},
    "Tajwar shaheen":{"pin":223344,"Balance":4500},
    "Inam ullah":{"pin":5678,"Balance":4000},
    "Yaseen Malik":{"pin":4564,"Balance":4530},
}
name=input("Enter your Name :")
pin=int(input("Enter your pin code :"))

if name in users and users [name]["pin"]==pin:
    print(f"WEllocme {name}")
    print("--------ATM Menu--------")
    print("1 - Balance Check")
    print("2 - Balance Add")
    print("3 - Balance Nikalna")
    print("4 - Back")

    choose=input("----Select Number----- : ")
    if choose=="1":
        print(f"Your Balance is {users[name]['Balance']} Rupay")
    elif choose=="2":
        Add=int(input("Enter your Add Balance : "))
        users[name]["Balance"]=users[name]["Balance"] + Add
        print(f"Your balance is {users[name]['Balance']} Rupay")
    elif choose=="3":
         Nikalna=int(input("Ketana Balance Nikalna ha lik do :"))
         if Nikalna>users[name]["Balance"]:
              print("Ap ka Balance Kam ha Account ma")
         else:
              users[name]["Balance"]=users[name]["Balance"] - Nikalna
              print(f"Ap ka Balance E tana  ha Account ma abi {users[name]["Balance"]} Rupay")

    elif choose=="4":
        print("Shukriya Allah Hafiz")
        print("Program Exit !")
else:
        print("Galat Name and pin code")
        print("Program Exit !")