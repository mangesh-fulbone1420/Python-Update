
a=100
b=200
print("Before Swap a = ",a)
print("Before Swap b = ",b)
a,b=b,a
print("After Swap a = ",a)
print("After Swap b = ",b)

#String swap
a="Hello"
b="World"       
print("Before Swap a = ",a)
print("Before Swap b = ",b)
a,b=b,a
print("After Swap a = ",a)
print("After Swap b = ",b)

#List swap
a=[10,20,30,40,50]
b=[60,70,80,90,100]
print("Before Swap a = ",a)         
print("Before Swap b = ",b)
a,b=b,a
print("After Swap a = ",a)
print("After Swap b = ",b)

#reverse string
a="Hello World"
rev=a[::-1]
print("Reverse of string is :",rev) 

#reverse Number 
num=1234567
revNm=0
while num > 0:
    rem=num%10
    revNm=revNm*10+rem 
    num=num//10
    print("Reverse of the Number is :",revNm) 
