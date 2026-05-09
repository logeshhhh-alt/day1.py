#type casting
a=int(input())
print(a)
print(type(a))
#Arithemetic operators
a=input("enter a number:")
b=input("enter a number:")
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)
#assignment operator
a=5
print(a)
a+=5
print(a)
a-=5
print(a)
a*=5
print(a)
#comparison operator
a=17
b=13
print(a==b)
print(a!=b)
print(a<b)
print(a>b)
print(a>=b)
print(a<=b)
#logical operator
a=50
b=25
if (a>25) and (b>10):
      print("successfully done")
else:
    print("failed")
    
a=True
print(not(a))

a=20
if not(a>25):
    print("done")
else:
    print("failed")
    
#identity operator
#special operator
a=[apple,banana,mango]
b=[apple,banana,mango]
print(a is not b)
a=b
print(a is b)

#membership operator
lst=[a,b,c,d]
print(a in lst)
print(a not in lst)
print(z in lst)

#bitwise operator
a=5
b=10
print(a&b)
print(a|b)
print(a^b)
print(~a)
print(2<<a)
print(a>>2)
