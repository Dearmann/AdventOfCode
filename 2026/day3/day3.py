from pathlib import Path

# Input
input_path = Path(__file__).parent / "input.txt"
lines = input_path.read_text().splitlines()
grid = [list(char) for char in lines]

# Part 1
min_coord = 0
max_coord = len(lines) - 1
square_count = 0

for y, row in enumerate(grid):
  for x, char in enumerate(row):
    if char == '#':
      isSquare = False
      for i in range(1, len(lines), 1):
        if x + i <= max_coord and grid[y][x + i] == '#':
          if y + i <= max_coord and grid[y + i][x] == '#':
            if x + i <= max_coord and y + i <= max_coord and grid[y + i][x + i] == '#':
              square_count += 1
              #print(f"Square found for: x:{x} y:{y} i:{i}")

print(f"Part 1: {square_count}")

# Part 2
square_count = 0

for y, row in enumerate(grid):
  for x, char in enumerate(row):
    if char == '#':
      isSquare = False
      for i in range(1, len(lines), 1):
        for rotation in range(0, len(lines), 1):
          if x + i <= max_coord and y + rotation <= max_coord and grid[y + rotation][x + i] == '#':
            if y + i <= max_coord and x - rotation >= min_coord and x - rotation <= max_coord and grid[y + i][x - rotation] == '#':
              if x + i - rotation <= max_coord and x + i - rotation >= min_coord and y + i + rotation <= max_coord and grid[y + i + rotation][x + i - rotation] == '#':
                square_count += 1
                #print(f"Square found for: x:{x} y:{y} i:{i} rotation:{rotation}")

print(f"Part 2: {square_count}")