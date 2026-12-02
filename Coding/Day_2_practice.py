#1
a=int(input("Enter First number: "))
b=int(input("Enter Second number: "))
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)

#2
x=int(input("Enter first number: "))
y=int(input("Enter second number: "))
print(x>y)
print(x<y)
print(x==y)
print(x!=y)

#3
nums=int(input("Enter a number to check even or odd: "))
if nums%2==0:
    print("The number is even")
else:
    print("The number is odd")

#4
num=10
print(num+=5)
print(num-=3)
print(num*2)
print(num/4)

#5
c=int(input("Enter a first number: "))
d=int(input("Enter a second number: "))
if c&d > 0:
    print("True")
if c|d >50:
    print("True")
if c&d/5:
    print("True")
