from pathlib import Path

# Input
input_path = Path(__file__).parent / "input.txt"
lines = [int(line) for line in Path(input_path).read_text(encoding="utf-8").splitlines()]

# Part 1
frequency = {}
for l in lines:
  frequency[l] = frequency.get(l, 0) + 1

top3 = sorted(frequency, key=lambda k: frequency[k], reverse=True)[:3]

print(f"Most common: {top3} | Top 3 multiplied = {top3.pop() * top3.pop() * top3.pop()}")

# Part 2
bottom3 = sorted(frequency, key=lambda k: frequency[k])[:3]

print(f"Least common: {bottom3} | Bottom 3 multiplied = {bottom3.pop() * bottom3.pop() * bottom3.pop()}")
