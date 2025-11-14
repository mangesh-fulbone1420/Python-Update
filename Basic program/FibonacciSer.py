#fibonacci series
#0,1,1,2,3,5,8,13,21,34
num = int(input("Enter The Number : "))

n1, n2 = 0, 1
print(n1, n2, end=" ")

for i in range(2, num):
    n3 = n1 + n2
    print(n3, end=" ")
    n1, n2 = n2, n3

