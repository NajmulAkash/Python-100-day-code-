print("Aj Hafta ha to 'ha' lik do Etawar ha to 'na' likdo")
chutti=input("ha ya na ma jawab do :")
ha="Hafta"
na="Etawar"
age=int(input("Enter your age :"))
if age<=5:
   tikit=0
elif age >=5 and age <=18:
   tikit=200
else:
   tikit=500

if chutti == "ha":
   tikit=tikit+100
   print(f"Chutti wal din hai,100 rupay zada laga ga")

if tikit==0:
   print("Thumhara tikit free hoga")
else:
   print(f"Tumhara tikit {tikit} rupay ka ha")
