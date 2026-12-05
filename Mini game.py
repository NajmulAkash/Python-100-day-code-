import random
computer=random.choice(["Pather","Qainchi","Kagaz"])
print("1 Pather")
print("2 Qainchi")
print("3 Kagaz")
insam=int(input("In masa ak choose karo :"))
if insam==1:
    if computer=="Pather":
        print("Ap game git gaya ha")
        print(computer)
    else:
      print("fail")
