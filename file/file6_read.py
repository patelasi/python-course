def file_read(fname):
    try:
        text = open (fname)
        print(text.read())
    except FileNotFoundError:
        print("file not found")

file_read("test.txt")