'''

If you want to learn how python memory management works, There are two conecpts you need to know
1) Reference counting
2) Garbage collection(GC)

'''


# Reference Counting

# a = 'Johnathan'

# b = a

# c = a



# print("ID of A : ",id(a))

# try:
#     print("ID of B : ",id(b))
# except NameError:
#     print('Name Error')

# print("ID of  C : ",id(c))

'''
--> Python provides some built-in modules to see a reference object in cpython.
--> sys.getrefcount() -- To inspect an object's reference count in cpython.

Note : getrefcount() itself temporarily adds a reference count, so it shows one count higher than you expect.

For Instance : If it does not have any reference of an object. It temporarily adds 1 and 1 so It will return output 2.

'''

# import sys


# count = sys.getrefcount('Johnathan')

# print('Count of reference : ',count)

#------------------------------------------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------------------------------------------

# Garbage collection

# import gc

# class Student():
#     pass

# student1 = Student()
# student2 = Student()

# student1.name = student2
# student2.name = student1

# del student1
# del student2

# print(gc.isenabled())

# print(gc.collect())

'''
2) gc module

--> It's used to interact with garbage collector.
---> gc.isenabled() --> It will helps to find out garbage collection is enabled or not.
---> gc.collection() --> It requests a garbage collection cycle.

'''

# a = [10,20,30]

# b = 24

# c = [10,20,30]


# print("ID of a : ",id(a))

# print("ID of b : ",id(b))

# print("ID of c : ",id(c))


'''
reference counting
'''

# a = [10,20,30]

# b = a

# c = [10,20,30]

# print("Id of a : ",id(a))

# print("Id of b : ",id(b))

# print('Id of c : ',id(c))

# b.append(40)

# print(a)

# print(c)


# Another example 

# import gc,sys
# class Student():
#     pass

# student1 = Student()

# student1.name="Alex" 

# print(sys.getrefcount(Student))
