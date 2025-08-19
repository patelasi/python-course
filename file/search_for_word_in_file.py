def search_word(filename, word):
    try:
        with open(filename,"r") as file:
            for i, line in enumerate(file, 1):
                if word in line:
                    print(f"Line {i}: {line.strip()}")
    except Exception as e:
        print("Error:", e)

search_word("file/example.txt", "line")