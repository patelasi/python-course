def copy_file(source, destination):
    try:
        with open(source, "r") as src, open(destination, "w") as dest:
            for line in src:
                dest.write(line)
        print("file copied successfully")
    except Exception as e:
        print("Error: ", type(e).__name__, ":", e)

copy_file("file/example.txt","file/example2.txt")