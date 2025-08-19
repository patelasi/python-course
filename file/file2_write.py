# f = open("demo.txt","a")

# f.write("I will move to react")
# f.write("\n after that nodejs")

# f.close()

# f = open("sample.txt", "a")
# f.close()

# f = open("demo.txt","r+")
# f.write("\nabc")
# print(f.read())
# f.close

# f = open("demo.txt","w+")
# f.write("\nabc")
# print(f.read())
# f.close

f = open("demo.txt","a+")
f.write("\nabc")
print(f.read())
f.close