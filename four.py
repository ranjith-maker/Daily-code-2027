
# 1) usual
# person = {
# "name" : "rohith",
# "age" : 55,
# "subject" : ['python', 'js', 'html', 'css'],
# "framework" : ('django', 'MERN', 'Express'),
# 0 : 'zero',
# 0.01 : 'Floating 0',
# False : 'boolean key'

# }

# print(person['name'])
# print(person['fullname']) 
# KeyError: 'fullname' when we try to adccess an unexisted key , it throws an error 
# assigning new values, just like JS 
# person['name'] = 'Rome'
# Adding new key-value pairs to dict
# person['second_name'] =  'Tokyo'
# print(person)


# 2) Using dict constructor, here NO Integer, Float, Boolean as keys

# person = dict(
#     name = 'Rohith',
#     age = 20,
#     arr = ['am', 'an', 'array-list'],
#     obj = ('am', 'an', 'object'),
# )

# print(person)

# 3) Using dict with a list of tuples , like array of objects

# person = dict([
# ('name', 'Rohith'),
# ('age', 20),
# ('subject', ['JS', 'html', 'css']),
# (22, 'Integer'),
# (False, 'boolean'),
# (10.20, 'Am floating')
# ])

# print(person)


# 4) Nested dictionaries,  objs
# student = {
#     'name' : 'Rohith',
#      'subjects' : {
#          'maths' : 100,
#          'english' : 200,
#          'total' : 300
#      }
# }

# print(student)
#  In python we use [] [] [] , In js we use .dot to acess the value , 
# print(student['name']) #Rohtih
# print(student['subjects']['maths']) # 100 

# Dict Methods like Obj methods

# student = {
#     'name' : 'Rohith',
#      'subjects' : {
#          'maths' : 100,
#          'english' : 200,
#          'total' : 300
#      }
# }
# Just like Object.keys()values()entries()
# print(student.keys()) dict_keys(['name', 'subjects'])
# print(student['subjects'].keys()) dict_keys(['maths', 'english', 'total'])
# print(student.items()) comes in tulpes dict_items([('name', 'Rohith'), ('subjects', {'maths': 100, 'english': 200, 'total': 300})])

# There are 2 ways to get values from a key 
# using Box [] - print(student['name'])  Rohith
# using get()  - print(student.get('name')) Rohith
# the diff between the two is [] gives throws us an error if written wrong key
# where as get()method gives us None,if written wrong key, so safe to use get()


# print(student.get('subjects')) {'maths': 100, 'english': 200, 'total': 300}

# so to get a nested dict values we need to use as many level depth that many.get() 
# print(student.get('subjects', {}).get('maths'))  100
# print(list(student.keys())) convert it into a list
# print(len(student)) 2 
# print(student.values())

# adds or updates 'city' at the top level of student, not inside a nested dictionary like 'subjects'
# student.update({'city' : 'Chennai'})
# Updating in nested dict
# student['subjects'].update({'science', 55})

# student['subjects'].update({'science' : 55})
# print(student)
# {'name': 'Rohith', 'subjects': {'maths': 100, 'english': 200, 'total': 300, 'science': 55}}

# new_name = {'name' : 'Rohith Signh',  'age' : 22 }
# student.update(new_name)
# print(student) {'name': 'Rohith Signh', 'subjects': {'maths': 100, 'english': 200, 'total': 300}, 'age': 22}
# student['subjects']['maths'] = 33
# print(student)


# Set in Python is Unordered list, Mutable but elements are immutable
# Set in python can only take Number, Float, Boolean, String, Tuple, cant store List and Dict as it is mutable 
# sets = { 1,3,3,5}
# print(sets) {1,3,5} 
# print(type(sets)) <class 'set'>
# print(len(sets))

# how to create a empty set, set()
# emptySet = set()
# print(type(emptySet)) <class 'set'>
# sets = { 1,3,5}

# sets.add(2)
# sets.add(5)
# sets.add(4)
# sets.add(54)
# sets.add('apna college')
# sets.add(('name' , 'Ranjith'))
# sets.remove(3)
# Pop returns a random value from a set as set doesnt have an index so it cant pop thestart or alst index
# randomValue = sets.pop()
# print(randomValue) 
# sets.clear()
# print(sets) 

# Union , combine both sets and returns a new set
# setA = { 1,2,3,4,5,6,7 }
# setB = {7,6,5,10,20,30,40}

# uni = setA.union(setB)
# print(uni) {1, 2, 3, 4, 5, 6, 7, 40, 10, 20, 30}

# Intersection will give us same in both sets and returns a new set

# interSection  = setA.intersection(setB)
# print(interSection) {5, 6, 7}


# Practice 

# obj = {
#     'table' :['a piece of furniture', 'list of facts and figures'] ,
#     'cat' : 'a small animal'
# }

# marks = {}

# marks['maths'] = input('Math Marks')
# marks['science'] = input('Science  marks')
# marks['social'] = input('Social marks')

# print(marks)
# {'maths': '10', 'science': '20', 'social': '30'}



# num = { 9, '9.0' }
# num ={9.0 , '9'}
# num = {
#     ( 'float', 9.0), ( 'Integer',9 )
# }
# print(num)  ('float', 9.0), ('Integer', 9)}


















