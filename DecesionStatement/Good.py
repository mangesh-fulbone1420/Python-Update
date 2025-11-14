
#num = eval(input("Enter a string: "))

#if num > 12 and num < 24:
 #   print (" Good Morning")
#if num >= 1 and num < 4:
 #    print ("Good Afternoon")
#else:
 #    print ("Good Evening")

import time

timestamp = time.strftime("%I : %M : %S")
print(timestamp)

timestamp = time.strftime("%I")
print(timestamp)
timestamp = time.strftime("%M")
print(timestamp)
timestamp = time.strftime("%S")
print(timestamp)

