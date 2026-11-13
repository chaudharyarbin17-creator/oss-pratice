
import argparse
from tabulate import tabulate

parser = argparse.ArgumentParser()
parser.add_argument("--name", required=True)
args = parser.parse_args()

print(f"Hello, {args.name}!")

tasks = [
    ["Python practice", 1, "Done"],
    ["GitHub upload", 1, "Done"],
    ["README update", 1, "Next"]
]

print(tabulate(
    tasks,
    headers=["Task", "Count", "Status"],
    tablefmt="grid"
))
