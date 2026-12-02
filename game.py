import random
computer=random.randint(1,100)
print("Computer na 1,100 tak ka besh ma number soj leya ha :")
print("Ab tum quest karo :")
for i in range (5):
    patakaro=int(input("Enter your parta value : "))

    if patakaro==computer:
        print("Ju apo ap jeet gaya :")
        break
    elif patakaro<computer:
        print("Is a thora bara number choose karo :")
    elif patakaro>computer:
        print("Is sa thora chuta number choose karo apo la jani :")

    if i==4:
        print("Wapla tum har ga ya !!!!")