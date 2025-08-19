# with open("practice.txt", "w") as f:
#     f.write("Hi, everyone\nwe are learning file I/O\n")
#     f.write("using java.\nI like programming in java")

# =====================================
# with open("practice.txt", "r") as f:
#    data = f.read()

# new_data = data.replace("java", "Python")
# print(new_data)    

# with open("practice.txt","w") as f:
#     f.write(new_data)
# ============================

# word = "learning"
# with open("practice.txt","r") as f:
#     data = f.read()
#     if (data.find(word) != -1):
#         print("Found!!!")
#     else:
#         print("Not found !!!")


# def check_word():
#     word = "learning"
#     with open("practice.txt","r") as f:
#         data = f.read()
#         if (data.find(word) != -1):
#             print("Found!!!")
#         else:
#             print("Not found !!!")
            
# check_word()




# def check_line():
#     word = "Python1"
#     data = True
#     line_no = 1
#     with open("practice.txt","r") as f:
#         while data:
#             data = f.readline()
#             if (word in data):
#                 print(line_no)
#                 return
#             line_no +=1
#     return -1

# print(check_line())

count=0
with open("practice.txt", "r") as f:
    data = f.read()
    print(data)
    nums = data.split(",")
    # print(nums)
    for val in nums:
        if(int(val) % 2 == 0):
            print(val)
            count+=1
    
print (count)
    # num = ""
    # for i in range(len(data)):
    #     if (data[i] == ","):
    #         print(int(num))
    #         num = ""
    #     else:
    #         num += data[i]

