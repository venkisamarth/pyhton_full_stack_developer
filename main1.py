name = "venaki"
print(name.lower())
print(name)
print(name.upper())

print(len(name))

print("ve" in name)
print("venkai\"this is the bacslash")
name  = 'Be"\'au'
print(name)
collage = "jain \n this is my collage"
print(collage)

# get the specific character from the string 
print(name[1])
print(name[2])
print(name[-1])
print(name[-2])


# range in python 
print(name[1:2])
print(name[1:7])
print(name[:7])
done = ""
done = False
if done: 
    print('yes')
else: 
    print("no")

print(type(done))  

done ="True"
print(type(done) == bool)
if done: 
    print("yes")
else:
    print("no")

book_1_read = True
book_2_read =False
read_any_book = any([book_1_read, book_2_read])
print(read_any_book)

ingredients_purchased = True
meal_cooked = False
ready_to_serve  = all([ingredients_purchased,meal_cooked])
print(ready_to_serve)

# number data types 
# number data types inn python

num1 = 2+3j
num2 = complex(2,3)
print(num2.real,num2.imag)
# BUilt in function 
print(round(5.5))
print(round(5.49))

print(round(5.49,1))
print(round(5.49))
print(round(3.49,1))

from enum import Enum
class State(Enum):
    INACTIVE = 0 
    ACTIVE = 1
print(State.ACTIVE.value)

print(State(1))
print(State["ACTIVE"])
print(State['ACTIVE'].value)
print(State.INACTIVE.value)

print(len(State))
print(list(State))
print(len(State))
print("________")
# print("what is your age? ")
# age =input("what is your age? ")
# print("Your age is " + age )


condition = False
name = "Beau"
if condition == True:
    print("The condition")
    print("Was True")
elif name == "Rager":
    print("Hello Roger")
elif name =="Syd":
    print("Hell Syd")
elif name == "Flavio":
    print("Hello Flavio")
else:
    print("The condition")
    print('was False')

Dogs = ["Roger", 1, "Syd", True, "Quincy", 7]
print("Roger" in  Dogs)

print(Dogs[2])
Dogs[2] = "Venki"

print(Dogs)
print(Dogs[-1])
print(Dogs[2:4])

print(len(Dogs))
Dogs.append("judah")
print(Dogs)

Dogs.extend(["venkatesh", 5])
print(Dogs)

# Dogs += ["ravi", raju]
print(Dogs)

Dogs.remove("Quincy")
print(Dogs)

print(Dogs.pop())
print(Dogs)

items = ["Roger", 1, "Syd", True , "Quincy", 7]
items.insert(2,"venkatesh M")
print(items)

items[1:1] = ["Test1", "Test2"]
print(items)

# sorting the items in the list 

# items.sort()
items = ["Rogar", "beau", "Bob"]
items.sort()
print(items)

itemscopy = items[:]
items.sort(key=str.lower)
print(items)
print(itemscopy)

print(sorted(items,key=str.lower))

# Tuple in python 
names =("Roger", "Syd")
names[-1]
names.index("Roger")
print(len(names))
      
print("Roger" in names)

names [0:2]

print(sorted(names))

names = ("Roger", "syd", "Beau")
names[-1]
names.index("Roger")
len(names)
print("Roger" in names)
print(sorted(names))

newTuple = names + ("Tina", "Quncy")
print(newTuple)

#Dictionaries
dog = { "name" : "Roger", "age" : 8, "color" : "green" }
dog["name"]
print(dog['name'])

dog['name'] = "raj"
print(dog['name'])
print(dog.get("name"))
print(dog.get("color" , "Brown" ))

print(dog.get("Color"))

print(dog.pop("name"))

print(dog)

print(dog.popitem())
print("color" in dog)
print(dog.keys())
print(dog.values())
print(dog.items())

dog ={ "name" : 'joy', "age" : '8', "color" : "white" }
print(list(dog.items()))
print(list(dog.values()))
print(list(dog.keys()))

dog["Favorite food"] = ["Meat"]
print(dog)

del dog["color"]

print(dog)

dogCopy = dog.copy()
print(dogCopy)


# sets in python
# give me the sets
set1  = { "Roger","Roger","syd" }
set2 = { "Roger"}
intersection = set1 & set2
print(intersection)

mod = set1 | set2
print(mod)

mod = set1 | set2 
print(mod)

mod = set1 - set2 
print(mod)

mod = set1 > set2 
print(mod)

print(len(set1))
print(list(set1))

# function in python 
# set of instruction when we NotImplementedError

def hello(): 
    print('Hello!')
hello()
hello()
hello()

# def hello(name,age):
#     print('Hello' + name)
# hello('"venki')
# hello("raju")
# hello()

def hello(name, age):
    print("Hello " + name + ", you are" +str(age)+ "years old!" )
hello("beau",39)


def change(value):
    value = 2
val = 1
change(val)

print(val)


def hello(name):
    print('Hello' +name + '!')
    return name
 
def  hello(name):
    if not name:
        return
    print("Hello " + name + "!")

hello(False)

def change(value):
    value['name'] = "Syd"
val = {"name" : "beau"}
change(val)

print(val)

def hello(name):
    print('Hello ' + name + "!")
    return 

def hello(name):
    if not name:
        return
    print("Hello " + name +"!")
hello(False)

hello("venki")
def hello(name):
    print("Hello " + name + '!')
    return name, "Beau", 8

print(hello('syd')) 


#scpope ov the varaible in python 
age = 8 
def test():
    print(age)

print(age)
test()

# this is the example of the golble varaibe in python 


def test():
    age = 8
    print(age)

print(age)
test()

# nested function in python 
# example of the nested python 
def talk(phrase):
    def say(word):
        print(word)
    words =phrase.split(' ')
    for word in words:
        say(word)
talk("I am  going to buy the milk")

def count():
    count = 0 
    def increment():
        nonlocal count 
        count = count + 1 
        print(count)

    increment()
count() 

# clousers in python

def counter():
    count = 0 
    def increment():
        nonlocal count 
        count = count + 1
        return count
    return increment 
increment =  counter()
print(increment)


print(increment())
print(increment())
print(increment())    

# objects in python 

age  = 8 
print(age.real)
print(age.imag)
print(age.bit_length())

items =[1,2]
items.append(3)
items.pop()
print(id(items))

age = age +1


# loops in python 
# while 
# for loop

# condition =True
# while condition == True:
#     print("The condition  is True")
    
# count = 0 
# while count < 10: 
#     print("the ocnition  is True")
#     count(items)

condition = True
while condition == True :
    print("The condiotn is True")
    condition = False 

count = 0 
while count  <10:
    print("The condtion is True")
    count = count + 1 
print("After the loop")















































