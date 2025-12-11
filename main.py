print("this is first line")

x = 10
y = 20

def func1():
    ...

# SOME_CONSTANT = 3.14

# if x <= SOME_CONSTANT:
#     if x < y:
#         print("x is less than y")
#     print("x is less than or equal to y")
# elif x == y:
#     print("x is equal to y")
# elif x > y or x >= y:
#     print("x is greater than y")

list1 = [1, 'a', 3.5, True]
# #        0, 1 , 2   , 3
# list2 = [ [1, 2], ['b', 'c'], [4.5, 5.5], [False, True] ]


# tuple1 = (1, 'a', 3.5, True) # you cannot change values in a tuple

# list1[2] = 4.5
# print(list1)

# def fun1 ():
#     print("this is fun1")
    
#     def fun2():
#         print("this is fun2")
    
#     fun2()


# for i in list1:
#     print("i is:", i)

# 0, 1, 2, 3, 4
for i in range(3, 12, 2):

    if i == 7: 
        continue
    
    print("i in range is:", i)

    
# def some_fun(): 

def add(x, y):
    print('I am some fun')
    return x + y

x = add(3, 4)
y = some_fun()
print(type(y))
