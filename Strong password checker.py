password=input("Enter your password : ")
bara_huruf=False
chota_huruf=False
number=False
for check in password:
    if check.isupper():
        bara_huruf=True
    elif check.islower():
        chota_huruf=True
    elif check.isdigit():
        number=True

if len(password)>=8 and bara_huruf and chota_huruf and number:
     print("Password Strong ha")
else:
     print("Password Week ha")