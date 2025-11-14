#armstrong Number 
#153 
#8208
num =int(input("Enter The Number :"))

temp=num
s=0

while num > 0:
    r=num%10
    s=s+r**3
    num=num//10
    
if temp == s:
    print("Your Enter Number Is Armstrong Number .")
else:
    print("Your Enter Number is not Armstrong Number .")
