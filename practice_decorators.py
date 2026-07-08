"""
# decorator example
def hello(fxn):
    print("Inside i_am")
    fxn()
    print("Outside i_am")

@hello
def printName():
   print("Shantanu")

#new = hello(printName)

#class and instance
# three ways instance method , classmethod  decorator and staticmethod

#instance 
class User:
    def __init__(self,name,email):
        self.name = name
        self.email = email
    
user1 = User("Shan", "shanu1211chauhan@gmail.com")

print(user1.name , user1.email)

#classmethod
class Handler:
    registry = {}

    @classmethod
    def register(cls, name):
        def wrapper(fn):
            cls.registry[name] = fn
            return fn

        return wrapper


@Handler.register("user")
def create_user():
    print("create users")

print(Handler.registry.get("user"))

#staticmethod

class Utility:

    @staticmethod
    def write_this(txt):
        print(txt)

Utility.write_this("shan")        
    
"""

#selction or condition statements
# if elif else can be used with or / and
"""
x= int(input("Enter the number \n"))

if x < 10:
    print(x,"is smaller than 10")

elif x > 15:
    print(x,"is greater than 15")

else:
    print(x,"might be smaller than 10")
"""

'''
#iteration
# for , while

#1.for loop

#example fibonaci series  0 1 1 2 3 5 i.e. a b a+b

x= int(input("Enter the number till you want series \n"))

a=0
b=1

print(a,"\n")
print(b,"\n" )
for i in range(2,x):
    c=a+b
    print(c,"\n")
    a=b
    b=c
'''
'''
# truthiness
# means python by default means true or false for some conditions even without explicitly telling true and false

#example 1, 10, [1,2,4,5] , {"suer":"spme"} -> true
#example 0, [] , "" , {} -> false

x = int(input("enter the number"))

if x:
    print("Example of truly truthiness")
else:
    print("Example of falsy")


'''
'''
#packing and unpacking

number = 1,2,3

print(number)

a,b,c = number
print(a,"\n")
print(b,"\n")
print(c,"\n")


x= [1,2,3]

a,b,c=x
print(a,"\n")
print(b,"\n")
print(c,"\n")


#packing and unpacking in arguments

def fxn(*num):
    print(num)  #here the num become tuple


fxn(a,b,c)


def fxn2(a,b,c):
     print(a,b,c)

fxn2(*number)

#packing and unpacking dictionaries

def dicFxn(name,email):
    print(name,email)

user = {
"name":"Shan",
"email":"Shanu1211chuahan@gmail.com"
}

dicFxn(**user)

def dicFxn2(**user):
    print(user)

dicFxn2(name="shan",email="shanu12")
'''

"""
#comprehension

#list
# regular method
#x=[]
#for i in range(5):
 #   x.append(i*i)

#print(x)

#comprehension method

#x=[i*i if i%2==0 else i*i*i for i in range(15) ]
#print(x)

a=0
b=1

for i in range(10):
      print(a,"\n")
      c=b+a
      a=b
      b=c
      
"""

import math
'''
def chunk(x,size):
     chs=[]
     inch=[]
     limit = size
     shouldBe = math.ceil(len(x) / size)
     last = x[len(x) - 1]
     for i in x:
        print(i)
        if limit > 0:
          print("if run")
          inch.append(i)
          limit -= 1
          remaining = shouldBe - len(chs)
          print("remaining",remaining)
          if remaining > 0 and i == last:
           print(last)
           print("run last")
           chs.append(inch)
           remain -=1
           inch=[]
        else:
          print("else run")
          chs.append(inch)
          inch=[]
          inch.append(i)
          limit = size-1 
        #remaining = shouldBe - len(chs)
        print("len of chs", shouldBe ,len(chs) , shouldBe -len(chs)) 
     return chs
'''

def chunk(x,size):
    chs=[]
    inch=[]
    last = x[len(x)-1]
    
    for i in x:
        print(i)
        inch.append(i)
        ll = size - len(inch)
        if ll == 0 :
            chs.append(inch)
            inch =[]
        elif ll > 0 and last == i :
            chs.append(inch)
            inch=[]
    return chs
# edge case i had if size is even but list len is odd the last remain
# edge case 2 if size is odd but list len is even 
#if chunk size is greater than list than error 
x=[1,2,3,4]
size = int(input("Enter chunk size"))

if not size > len(x):
   c = chunk(x,size)
   print(c)
else:
    print("chunk size is greater than list ")

#new = [i for i in x]
#print(new)

