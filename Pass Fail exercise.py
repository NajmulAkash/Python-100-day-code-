software=int(input("Enter your software number :"))
hardware=int(input("Enter your hardware number :"))
math=int(input("Enter your math number :"))
urdu=int(input("Enter your urdu number :"))
science=int(input("Enter your science number :"))

total=software+hardware+math+urdu+science
percentage=total/500*100
print(percentage)
if percentage>80:
    print("A+ Grate")
elif percentage>70<=80:
    print("A Grate")
elif percentage>60<=70:
    print("B Grate")
elif percentage>50<=60:
    print("C Grate")
else:
    print("Try again")