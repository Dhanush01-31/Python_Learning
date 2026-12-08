'''

--> Shallow copy : Create a newer outer object, But nested objects are still shared (not independently copied)

Shallow copy
a

Outer list
Nested list 1
[10, 20]


b

Outer list
Nested list 1
[10, 20]



Both outer lists point to the same nested list.


'''
# import copy

# a = [[10,20],[30,40]]

# b = copy.copy(a)

# print(a is b)

# print( a[0] is b[0])

#print(f'Id of a : {id(a[1])} | Id of b : {id(b[1])}')

# b[0].append(50)

# print(a)

#-----------------------------------------------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------------------------------------------

'''
--> Deep copy : Creates a newer outer object and copies the nested objects

Deep copy
a
Nested list A
[10, 20]


b
Nested list B
[10, 20]



The nested lists are independently copied.

'''

# import copy

# a = [[10,20],[30,40]]

# b = copy.deepcopy(a)

# print(a is b)

# print(a[0] is b[0])

# print(f'Id of a : {id(a[0])} | Id of b : {id(b[0])}')

# b[0].append(50)

# print(a)
