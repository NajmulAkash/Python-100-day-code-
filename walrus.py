# a=True
# print(a:=False)

# number=[1,2,3,4,5]
# while(n:=len(number))>0:
#  print(number.pop())

najmul=False
print(najmul)
print(najmul:=True)

foods=list()
while True:
    food=input("What food do you like ?: ")
    if food== "quite":
        break
    foods.append(food)

foods=list()
while(food:=input("What food do you like?: "))!="quite":
    foods.append(food)

