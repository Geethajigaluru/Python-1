#1
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
print(a+b)
print(a-b)
print(a*b)
print(a/b)
a+=10
b*=2
print(a)
print(b)

#2
x=int(input("Enter first number: "))
y=int(input("Enter second number: "))
print(x > y)
print(x<=y)
print(x==y)
print(x!=y)

#3
age=int(input("Enter your age: "))
x="Eligible to vote" if age>=18 else "Not eligible to vote"
print(x)

#4
a=[10, 20, 30, 40]
b=a
c=[10, 20, 30, 40]
print(20 in a)
print(50 not in a)
print(a is b)
print(a is c)
print(a == c)
num=int(input("Enter a number: "))
print(num>=10 and num<=40)

#5
p=int(input("Enter first subject marks: "))
q=int(input("Enter second subject marks: "))
r=int(input("Enter third subject marks: "))
total=p+q+r
average=total/3
is_pass=p>=35 and q>=35 and r>=35
if is_pass==True:
    result="Excelent" if average>=85 else "Good" if average>=60 else "Needs Improvement"
else:
    result="Fail"

print("Total marks: ",total)
print("Average: ",average)
print("Result: ",result)