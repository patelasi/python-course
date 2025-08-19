f = open("demo.txt","r")

# data = f.read()
# data = f.read(5)

data = f.read()
print(data)
line1 = f.readline()
print(line1)

line2 = f.readline()
print(line2)
# print(data)
# print(type(data))
f.close()