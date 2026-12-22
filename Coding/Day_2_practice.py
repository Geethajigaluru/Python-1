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
num+=5
print(num)
num-=3
num(num)
num*=2
print(num)
num/=4
print(num)

#5
c = int(input("Enter first number: "))
d = int(input("Enter second number: "))

print("Both are positive:", c > 0 and d > 0)

print("At least one is greater than 50:", c > 50 or d > 50)

print("Both are divisible by 5:", c % 5 == 0 and d % 5 == 0)
