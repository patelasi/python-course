def read_large_file(filename):
    try:
        with open(filename, "r") as file:
            for line in file:
                print(line.strip())
    # except Exception as e:
    #     print("File not found: ", e)
    except Exception as e:
        print("Unexpected error occurred →", type(e).__name__, ":", e)

read_large_file("file/example.txt")