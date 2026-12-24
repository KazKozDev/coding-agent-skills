import argparse
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser(prog="wordtop")
parser.add_argument("file", type=Path)
parser.add_argument("--top", type=int, default=10)
args = parser.parse_args()
for word, count in Counter(args.file.read_text().lower().split()).most_common(args.top):
    print(count, word)
