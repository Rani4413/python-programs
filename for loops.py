for i in range(5):
    print(i)
#second program 
for i in range(1,6):
    print(i)
# third program
for i in range(2,10,2):
    print(i)
# program on the list 
fruits=["apple","banana","mango"]
for fruits in fruits:
    print(fruits)
# program on string
Name="python"
for ch in Name:
    print(ch)
#program on nested for loop
for i in range(3):
    for j in range(2):
        print(i,j)
#program on breack 
for i in range(10):
    if i==5:
        break
    print(i)
# program on continue
for i in range (5):
    if i==3:
        continue
    print(i)
#even number program 
for i in range(2,11,2):
 print(i)
 #odd number program 
 for i in range(1,10,2):
     print(i)
# table of 5
for i in range(1,11):
    print(5*i)
#sum program
sum=0
for i in range(1,6):
    sum=sum+i
    print(sum)
#nested for loop 
rows=int(input("enter the number:"))
for i in range(1,rows+1):
    for j in range(i):
        print(i,end="")
    print()
n=int(input("enter number"))
for i in range(1,11):
    print(n,"*",i,"=",n*i)