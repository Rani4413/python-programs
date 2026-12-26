age=int(input("enter your age:"))
if age<5:
    print("ticket is free")
elif age>=5 and age<=17:
    print("ticket price is=100")
elif age>=18 and age<=59:
    print("ticket price is=200")
else:
    print("ticket price is=120")