import argparse
parser = argparse.ArgumentParser()
parser.add_argument("name", help="Your name")
parser.add_argument("--age", type=int, help="Your age")

args = parser.parse_args()

if args.age:
    print(f"{args.name} is {args.age} Year old")
else:
    print(f"{args.name}'s age is unknown ")