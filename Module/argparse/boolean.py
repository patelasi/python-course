import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--verbose", action="store_true", help="ENable verbose mode")

args = parser.parse_args()

if args.verbose:
    print("Verbose mode is on")
    
else:
    print("Verbose mode is off")