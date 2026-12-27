
# print('am a third lecture')
#  can store diff types of data in a list just like array in JS
# marks = [10,20,30,40,50, 'Three hundred', 10.45, True, None, ' ']

# print(marks)

# print(type(marks))
# print(len(marks))

# marks[2] = 'am a two'
# print(marks)
# print(marks[10])

# slice 

# print(marks[1:4]) // [20,30,40]

# print(marks[1:]) [20,30,40,50, 'Three hundred', 10.45, True, None, ' ']

# print(marks[:1]) [10]

# print(marks[:-1]) [10, 20, 30, 40, 50, 'Three hundred', 10.45, True, None]


# how to add items at the start or middle instead?

# To add multiple items at the beginning or middle of a Python list, use slice assignment rather than extend() or insert().
# (list.insert() only inserts a single object at an index—passing a list to insert()
# nests the list inside it.)
# Adding multiple items at the beginning
# Assign an iterable to the slice [:0]:

# items = [3, 4, 5]
# items[:0] = [1, 2]
# print(items) [1, 2, 3, 4, 5]


# items[2:2] = [10,20,30]
# print(items) [3, 4, 10, 20, 30, 5]

# Removing a range of elements
# Assign an empty list [] (or any empty iterable) to list[start:stop], 
# which is equivalent to del list[start:stop]:
# nums = [10, 20, 30, 40, 50, 60]

# Remove elements at index 1, 2, and 3
# nums[1:4] = []
# print(nums)  # [10, 50, 60]

# Equivalent using del
# del nums[1:2]
# print(nums)  # [10, 60]


# Replace any elem in a list 
# arr = [0,1,2,3,4]
# arr[1:4] = [10,20,30]
# print(arr) [0, 10, 20, 30, 4]




# Append 
# arr = [10,5,20,30]
# arr.append(50)
# print(arr) [10, 5, 20, 30, 50]

# Sort in ascending
# arr.sort()
# print(arr)  [5, 10, 20, 30]
# Sort in Descending 
# arr.sort(reverse=True)
# print(arr) [30, 20, 10, 5]
# arr = ['a','d','e','c','f','b']
# arr.sort() ['a', 'b', 'c', 'd', 'e', 'f']
# arr.sort(reverse=True) ['f', 'e', 'd', 'c', 'b', 'a']
# print(arr)



# arr.reverse()
# print(arr) [30, 20, 5, 10]

# inserting elem at the index, not in JS
# arr.insert(2, 88)
# print(arr) [10, 5, 88, 20, 30]

# re,omving an elem in arr , we have splice in JS, that requires index 
# arr.remove(30)
# print(arr) [10, 5, 20]

# pop takes a index value and deletes that value
# arr.pop(2)
# print(arr) [10, 5, 30]

# copy method is ued when we wanna store it in another variable
# clone = arr.copy()
# print(clone) [10, 5, 20, 30]

# extend always takes an array of elems , no 2 comma separated values can it take 
# arr.extend([1,2,3])
# print(arr) [10, 5, 20, 30, 1, 2, 3]


# Tuples
# It is like an list only but it is immutable
# tup = (1,2,3,4)
# print(type(tup)) <class 'tuple'>

# Can Access like this 
# print(tup[0]) 1 
# print(tup[2]) 3

# Can't assign it, just like string
# tup[2]= 1515 ===>  'tuple' object does not support item assignment

# syntax is, bracket as well as comma after one elem or else this'll happen

# tup = (1)
# print(type(tup))  <class 'int'>
# print(tup) 1 
# because in python we can write a number in (1+2) like this also, 
# thats why its imp. to sepaarate with comma

# Tuple only has 2 methods
# tup = (1,2,3,40,40)
# print(tup.index(40))  # index takes an element and returns their first index 

# print(tup.count(40)) # count tells how many it appears inside a tuple

# print(tup[1:2]) (2,)

# Practice Questions 
# 1) take 3 movies from user and save it in a list
# one = input('what is your 1st fav movie ? ')
# two = input('what is your 2nd fav movie ? ')
# three = input('what is your 3rd fav movie ? ')

# arr = []
# arr.append(one)
# arr.append(two)
# arr.append(three)
# print(arr) # ['Dangal', 'PK', '3 Idiots']

# another way with one varibale

# mov = input('what is your 1st fav movie ? ')
# arr.append(mov)
# mov = input('what is your 2nd fav movie ? ')
# arr.append(mov)
# mov = input('what is your 3rd fav movie ? ')
# arr.append(mov)
# print(arr)

# arr.append(input('what is your 1st fav movie ? '))
# arr.append(input('what is your 2nd fav movie ? '))
# arr.append(input('what is your 3rd fav movie ? '))
# print(arr)

# 2) check if a list contains palindrome of elems
# arr = [1,'abc','abc',1] 

# clone = arr.copy()
# clone.reverse()

# print(arr == clone) True




 
























































