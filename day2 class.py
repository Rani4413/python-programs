target=7
for i in range(1,11):
    if i==target:
        print("number found:",i)
        break
    print("cheking:",i)
#continue program 
for i in range(1,6):
    if i==3:
        continue
    print(i)
# skip multiples of 5
for i in range(1,21):
    if i%5==0:
        continue
    print(i)

# star pattern
for i in range(1,6):
    print("*"*i)
# revers pattern 
for i in range(5,0,-1):
    print("*"*i)
# numbers pattern 
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()
#revers numbers pattern
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end="")
    print()   
# string indexing
name="python"
print(name[0])
print(name[1])
print(name[4])
print(name[-1])
print(name[-3])
print(name[3:])
print(name[1:4])
#string slicing program 
text="python program"
print(text[0:6])
print(text[0:3])
print(text[::-1])
#pallindrom program 
#word=input("enter word")
#revers=word[::-1]
#if word==revers:
    #print("palindrom")
#else:
   # print("not palindrom")
#upper and lowercase 
name="python program"
print(name.upper())
print(name.lower())
#title 
text="python program"
print(text.title())
print(text.capitalize())
#strip()
name="rahul"
print(name.strip())
#replace
text="i like java"
print(text.replace("java","python"))
# split
sentence="python is easy"
words=sentence.split()
print(words)
#password length check
#password=input("enter password:")
#if len(password)>=8:
    #print("password accepted")
#else:
    #print("password two short")


