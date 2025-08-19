# print("Alphabet A-Z:", end=" ")
# for i in range(65,91):
#     print(chr(i), end=" ")

# print("\nAlphabet a-z:", end=" ")
# for i in range(97,123):
#     print(chr(i), end=" ")

##################################################

# import string

# print("Alphabet A-Z:", " ".join(string.ascii_uppercase))
# print("Alphabet a-z:", " ".join(string.ascii_lowercase))

###############################################

# print("Alphabet A-Z:", " ".join([chr(i) for i in range(65,91)]))
# print("Alphabet a-z:", " ".join([chr(i) for i in range(97,123)]))

####################################################

# print("Alphabet A-Z:", end=" ")
# i = 65

# while i <= 90:
#     print(chr(i), end= " ")
#     i += 1

# print("\nAlphabet a-z:", end=" ")

# i = 97

# while i <= 122:
#     print(chr(i), end=" ")
#     i += 1
#################################################################

print("Alphabet A-z:", " ".join(map(chr, range(65, 91))))
print("Alphabet a-z:", " ".join(map(chr, range(97,123))))