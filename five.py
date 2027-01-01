# Lecture 5 : Loops in Python | While & For Loops | Python Full Course 



# count = 1
# while count <= 5:
#     print(count)
#     count += 1


# i = 5 
# while i >= 1:
#     print(i)
#     i -= 1


# i = 5 
# while i < 6:
#     print(i)
#     i += 1

# Print from 1 to 100 

# count = 1 
# while count <= 100:
#     print(count)
#     count += 1

# Print 100 to 1 
# count = 100 

# while count >= 1:
#     print(count)
#     count -= 1

# nums = [10, 20, 30, 40, 50]

# i = 0 

# while i < len(nums):
#     print(nums[i])
#     i += 1

# while i <= len(nums)-1:
#     print(nums[i])
#     i += 1


# 10
# 20
# 30
# 40
# 50

# Table ans printing
# n = int(input('number ')) 
# i = 1
# while i <= 10:
#     print( n * i )
#     i += 1


# Find x in tuple with Break 
# nums = (10, 20, 30, 40, 50)
# i = 0
# x =  40
# end = len(nums) -1 
# while i <= end:
#     if(x == nums[i]):
#         print('Found at', i)
#         break
#     i += 1
# Found at 3


# Use continue by skipping 3rd index 
# nums = (10, 20, 30, 40, 50)
# i = 0
# end = len(nums)- 1 

# while i <= end:
#      value = nums[i]
#      i += 1
#      if(value == 30):
#           continue
#      print(value)
 


# i  = 1
# while i <= 10:
#     if(i % 2 == 1):
#         i += 1
#         continue
#     print(i)
#     i+=1
# 2 4 6 8 10 

# For Loop 

# arr = [1,2,3,4,5,6,7,8,9,10]

# for val in arr:
#     print(val)

# 1,2,3,4,5,6,7,8,9,10


# fruits = ["apple", "banana", "cherry", "date"]

# for val in fruits:
#     print(val)

# name = 'apna college'

# for char in name:
#     print(char)


# arr = (1,2,3,4,5,6,7,8,9,10,9)
# x = 9
# i = 0
# for val in arr:
#     if(val == x):
#         print(x, 'found at', i)
#     i+=1    
# 9 found at 8
# 9 found at 10

# Range is the one that increases by 1 automatically
# Range has 3 things like Range(start, stop, step)
# Start = where to start, Stop = Where to stop (it always stops one no. before ), 
# Step = How many no. we wanna increase, default is 1
 
# print(sequence[0]) 0
# print(sequence[1]) 1 
# print(sequence[2]) 2 

# sequence = range(5, 10)
# for val in sequence:
#     print(val)

# Printing only Even numbers
# for val in  range(2 , 101, 2):
#     print(val)

# Using Range 1 to 100
# for val in range(1,101):
#     print(val)

# Using Range 100 to 1
# for val in range(100,0, -1):
#     print(val)

# multiply of 5 
# i  = 5
# for val in range(1,11):
#     print(val * i )


# for val in range(5):
#     pass

# print('Skipped the loop work and printing outside the loop')

# Printing sum of n numbers
# n = 10
# total = 0
# for val in range(n+1):
#     total += val
# print(total)

# Factorial in Python
# n = 5
# sum =1
# for val in range(1,n+1,1):
#     sum *= val
# print(sum)
































