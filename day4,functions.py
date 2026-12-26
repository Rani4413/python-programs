def welcome():
    print("welcome to students")
welcome()
#greet function
def greet():
    print("hello students")
    print("welcom to python trainig")
greet()  
# add two sums  
def add():
    a=10
    b=20
    print("sum:",a+b)
add()
#arguments
def add(a,b):
    print(a+b)
add(20,10)    
add(40,50)
add(30,80)
#program2
def chek_even_odd(number):
    if number %2==0:
        print("even")
    else:
        print("odd")
chek_even_odd(10)  
chek_even_odd(5)
#check grad calculator  
def calculator_grade(marks):
    if marks>=90:
        print("A grade")
    elif marks>=75:
        print("B grade")
    elif marks>=60:
        print("C grade")
    elif marks>=40:
        print("pass")
    else:
        print("fail")
calculator_grade(87) 
#return program
def add(a,b):
    return a+b
result=add(10,20)
print(result)
#fuction with return
def add(a,b):
    return a+b
total=add(10,50)
print("total:",total)
#function use to simple intrast
def simple_interast(p,t,r):
    si=(p*t*r)/100
    return si
result=simple_interast(100,20,30)
print("simple_interest:",result)
#method two
def simple_interest(p,t,r):
    si=(p*t*r)
    print("simple_interest:",result)
simple_interast(1000,5,100)    
#defalt argument
def greet(name="student"):
    print("welcom",name)
greet() 
greet("rani") 
#discount calculator
def final_price(amount,discount=10):
    discount_amount=amount*discount/100
    return amount-discount_amount
print(final_price(1000))
print(final_price(1000,2))
