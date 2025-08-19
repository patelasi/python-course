import csv

def read_csv(filename):
    try:
        with open(filename,"r") as file:
            reader = csv.reader(file)
            # print(reader)
            for row in reader:
                print(row)
    except Exception as e:
        print("Error:", e)

read_csv("file/example.txt")