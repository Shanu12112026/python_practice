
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
