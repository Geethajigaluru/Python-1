#1
name="Geetha"
college="""Garden city university"""
course="Engineering"
favourite_hobby='Singing'
print(name)
print(college)
print(course)
print(favourite_hobby)

#2
sentence=input("Enter a sentence: ")
print(sentence.upper())
print(sentence.lower())
print(len(sentence))
print(sentence[0])
print(sentence[-1])

#3
is_student=True
has_completed_python=False
print(is_student)
print(type(is_student))
print(has_completed_python)
print(type(has_completed_python))

#4
a=input("Enter first word: ")
b=input("Enter second word: ")
print(a==b)
print(len(a)>len(b))
print(len(a)==len(b))

#5
password=input("Enter your password: ")
if len(password)>=8 and " " not in password:
    print("True")
else:
    print("False")
