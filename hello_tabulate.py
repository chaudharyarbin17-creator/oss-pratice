import argparse
from tabulate import tabulate

parser = argparse.ArgumentParser()
parser.add_argument("--name", default="World")
args = parser.parse_args()

rows = [
    ["Student Name", args.name], 
    ["Assignment Status", "Chapter 8 Submitted Successfully"],
    ["Active Tool", "tabulate"]
]

print(tabulate(rows, tablefmt="grid"))
