import argparse

parser = argparse.ArgumentParser(description="A simple argument parser")
parser.add_argument("name", type=str, help="your name")
args = parser.parse_args()
print(type(args.name))
print(f"Hello, {args.name}")