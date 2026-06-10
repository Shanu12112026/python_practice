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


