
#comprehension

#list
# regular method
#x=[]
#for i in range(5):
 #   x.append(i*i)

#print(x)

#comprehension method

x=[i*i if i%2==0 else i*i*i for i in range(15) ]
print(x)

'''
a=0
b=1

for i in range(10):
      print(a,"\n")
      c=b+a
      a=b
      b=c
      
'''