# my_list = [1, 2, 3]
# my_set = {4, 5, 6}
# my_tuple = (7, 8, 9)
# my_dict = {'a': 10, 'b': 20}

# print("List: ", my_list)
# print("Set: ", my_set)
# print("Tuple: ", my_tuple)
# print("Dict: ", my_dict)

#######################################

#Use FOR loop

# my_list = [1, 2, 3]
# my_set = {4, 5, 6}
# my_tuple = (7, 8, 9)
# my_dict = {'a': 10, 'b': 20}

# print("List elements:")
# for item in my_list:
#     print(item)

# print("Set elements:")
# for item in my_set:
#     print(item)

# print("Tuple element:")
# for item in my_tuple:
#     print (item)

# print("Dict elements:")
# for key, value in my_dict.items():
#     print( key, ":", value)

############################################
# my_list = ['apple', 'banana', 'cherry']
# my_set = {'dog', 'cat', 'mouse'}
# my_tuple = ('red', 'green', 'blue')
# my_dict = {'x': 100, 'y': 200}

# print("List: ", ",".join(my_list))
# print("Set: ", ','.join(my_set))
# print("Tuple: ", ','.join(my_tuple))
# print("Dictionary:", ','.join(f"{k}: {v}" for k,v in my_dict.items()))

####################################################

# my_list = [1, 2, 3]
# my_set = {4, 5, 6}
# my_tuple = (7, 8, 9)
# my_dict = {'a': 10, 'b': 20}

# print("List:", *my_list)
# print("Set: ", *my_set)
# print("Tuple: ", *my_tuple)
# print("Dict: ", *my_dict.items())

#########################################################
#List Append and remove

# numbers = [10, 20, 30]
# numbers.append(40)
# numbers.remove(20)
# print(numbers)

########################################
#List slicing and reversing
# fruits = ["apple", "banana", "cherry", "date"]
# slice_fruits = fruits[1:3]

# fruits.reverse()

# print("Slice:", slice_fruits)
# print("Reversed:", fruits)
###########################################

# Set  add and remvove elements
# colors = {"red", "green", "blue"}
# colors.add("yellow")
# print(colors)
# colors.remove("green")
# print(colors)
# colors.discard("green") 

###################################################

#Set union and intersection

# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}

# union_set = a | b
# intersection_set = a & b
# print("Union:", union_set)
# print("Intersection: ", intersection_set)

##################################################

#Tuple concatenation

# tuple1 = (1, 2, 3,4)
# tuple2 = (4, 5)
# new_tuple = tuple1 + tuple2
# print(new_tuple)

#########################################

#tuple unpacking

# person = ("Alice", 25, "Engineer")

# name, age ,profession = person
# print("Name:", name)
# print("Age:", age)
# print("Profession:", profession)

########################################

#Dict Add and delete

student = {"name": "Bob", "Age": 18}
student["grade"] = "A"
print(student)

for key in student.values():
    print(key)

# del student["Age"]
# print(student)
