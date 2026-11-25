#1
name=input("Enter your name: ")
age=int(input("Enter your age: "))
college=input("Enter your college name: ")
print(name)
print(age)
print(college)

#2
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
print(a+b)
print(a-b)
print(a*b)
print(a/b)

#3
n=int(input("Enter a number: "))
if n%2==0:
    print(f"{n} is even number")
else:
    print(f"{n} is odd number")
    
#4
x=int(input("Enter a number: ")) 
if x>0:
    print(f"{x} is Positive")
elif x<0:
    print(f"{x} is Negative number")
else:
    print(f"{x} is zero")

#5
c=int(input("Enter first number: "))
d=int(input("Enter second number: "))
e=int(input("Enter third number: "))
if c>d and c>e:
    print(f"Largest is {c}")
elif d>c and d>e:
    print(f"Largest is {d}")
else:
    print(f"Largest is {e}")