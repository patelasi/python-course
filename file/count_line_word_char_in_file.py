def count_file_stats(filename):
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
            num_lines = len(lines)
            # print(line)
            num_words = sum(len(line.split()) for line in lines)
            num_char = sum(len(line) for line in lines)
            print(f"Lines: {num_lines}, Words: {num_words}, char: {num_char}")
    except Exception as e:
        print("Error: ", e)

count_file_stats("file/example.txt")