#1
name=input("Enter your name: ")
print(name.upper())
print(name.lower())

#2
sentence=input("Enter a sentence that contains space at beginning and end: ")
print(sentence.strip())

#3
sentene="I love Java"
print(sentene.replace("Java","Python"))

#4
text="Programming"
print(text[:4])
print(text[-4:])
print(text[2:7])
print(text[::-1])

#5
names=input("Enter your full name: ")
names=names.strip()
print(names.upper())
print(names[0:3])
print(names.replace(" ","_"))