import argparse
import sys
parser=argparse.ArgumentParser(description="simple calculator")
parser.add_argument("num1",type=int,help="Enter first number")
parser.add_argument("num2",type=int,help="Enter second number")
parser.add_argument("operation",type=str,help="Enter operation")
args=parser.parse_args()
if args.operation=="add":
    print(args.num1+args.num2)
elif args.operation=="subtract":
    print(args.num1-args.num2)
elif args.operation=="multiply":
    print(args.num1*args.num2)
elif args.operation=="divide":
    print(args.num1/args.num2)
else:
    print("Invalid operation")
    sys.exit(1)