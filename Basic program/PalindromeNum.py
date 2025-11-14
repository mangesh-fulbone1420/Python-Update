#Palindrome Number 
#121,131,141,151,161.171
num =int(input("Enter the Number : "))

s=0

temp=num

while(num > 0): 
    rem = num % 10
    s= (s * 10) + rem

    num = num // 10

if (temp == s) :
    print("Your Enter Number Is Palindrome Number .")  
else:
    print("Your Enter Number is Not Palindrome Number .") 


