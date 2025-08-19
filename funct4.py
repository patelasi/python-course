def print_list(list,index=0):
    if(index == len(list)):
        return
    print(list[index])
    print_list(list,index+1)
    

fruits = ["mango","apple","litchi","banana"]
print("length=====",len(fruits))

print_list(fruits)