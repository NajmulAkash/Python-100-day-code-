numbers=[]
for i in range (5):
    n=int(input("Enter your number : "))
    numbers.append(n)
lagrest=numbers[0]
second=numbers[0]

for num in numbers:
    if num>lagrest:
        second=lagrest
        lagrest=num
    elif num>second and num !=lagrest:
        second=num

print("sab sa bara number hai:",lagrest)
print("Doosara sab sa bara number:",second)