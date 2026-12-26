# accessing list eliments
studentes=["rahul", "priya","arun"]
print(studentes[0])
print(studentes[1])
print(studentes[2])
print(studentes[-1])
#slicing list
num=[10,20,30,40]
print(num[:3])
print(num[2:])
print(num[::-1])
#list method
studentes=["rahul","priya","arun"]
studentes.append("arun")
print(studentes)
studentes.insert(1,"priya")
print(studentes)
studentes.remove("arun")
print(studentes)
studentes.pop(1)
print(studentes)
studentes.sort()
print(studentes)
studentes.sort(reverse=True)
print(studentes)
studentes.reverse()
print(studentes)
# looping through list
studentes=["rani","arun","rani"]
for studentes in studentes:
    print(studentes)
# total marks 
marks=[20,50,40,50]
total=0
for marks in marks:
    total=total+marks
print("total:",total)
# average 
marks=[20,75,60,80]
total=sum(marks)
average=total/len(marks)
print("average:",average)
passed=0
for marks in marks:
    if marks>40:
        passed+=1
        print("studentes passed:",passed)
 #search some item   
#students=["rahul","priya","arun"]    
#name=input("enter student name:")
#if name in students:
    #print("student found")
#else:
    #
    # print("student not found ")
#separete even or odd 
num=[30,75,80,90]
eve=[]
odd=[]
for num in num:
    if num %2==0:
        eve.append(num)
    else:
        odd.append(num)
        print("even:",eve)
else:
    print("odd:",odd)
# sets
skills=["python","java","python","sql","java"]
skills=set(skills)
print(skills)
#sets2
numbers={20,30,20,30}
print(numbers)
#set methods
skills={"python","java","sql"}
skills.add("c++")
print(skills)
skills.remove("java")
print(skills)
skills.discard("sql")
print(skills)
# dectionary
student={"name":"rahul","age":20,"marks":85}
print(student["name"])
print(student["age"])
print(student["marks"])
student["marks"]=95
print(student)
student["branch"]="cse"
print(student)
student.pop("age")
print(student)
print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))
for key in student:
    print(key)
    for key,value in student.items():
        print(key)
#student information system
#student={}
#student["name"]=input("enter your name:")
#student["roll"]=int(input("enter roll number:"))
#student["branch"]=input("enter branch:")
#student["marks"]=int(input("enter your marks"))
#print("\n student details")
#for key,value in student.items():
    #print(key,":",value)
#product price
products={"lapotop":5000,"mouse":200,"keyboard":100}
product=input("enter product:")
if product in products:
    print("price:",products[product])
else:
    print("product not found")
#largest number
num=[10,50,20,40,30]
print("height:",max(num))
#remove duplicates
num=[5,2,5,3,2,4]
num=set(num)
print(num)
result=[]
for num in num:
    if num not in result:
        result.append(num)
print(result)


    