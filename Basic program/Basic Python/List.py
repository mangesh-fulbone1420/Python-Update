
num=[1,2,3,4,5,6,7]
print(num)
print(type(num))
print(len(num))

# Append list
num1=[10,20,30,40,40,50]
print(num1)
num1.append(70)
print(num1)
num1.insert(1,14)
print(num1)
num1.extend([60,80,90,100])
print(num1)

# Remove element from list
num1.remove(60)
print(num1)

num1.pop(4)
print(num1)

#sum of list
sum=sum(num1)
print("Sum of list is :",sum)

#max of list
maxNum=max(num1)
print("Max of the List is :",maxNum)
#Insert element At specific position
num1.insert(3,70)
print(num1)
#sort list
num1.sort()
print("Sorted list is :",num1)

#reverse list
num1.reverse()
print("Reversed list is :",num1)

#Accsess last element
last=num1[-1]
print("List of last element is :",last)


