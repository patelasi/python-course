with open("file/example.txt", "r") as file:
    content = file.read()
    words = content.split()
    print(words)
    print("Number of words: ", len(words))
    
    line = content.splitlines()
    print("\n", line)
    print("number of lines: ", len(line))