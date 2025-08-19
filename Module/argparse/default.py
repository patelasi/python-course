import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--count", type=int, default=5, help="Number of times to greet")

args = parser.parse_args()

for i in range(args.count):
    print("Hello!!!")