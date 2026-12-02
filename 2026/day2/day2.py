from pathlib import Path

# Input
input_path = Path(__file__).parent / "input.txt"
robot_program = list(input_path.read_text())

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
start = waypoints[0]

# Part 1
def get_distance(current: chr, to: chr):
  distance = waypoints.index(to) - waypoints.index(current)
  if distance <= 0:
    distance += waypoints.__len__()
  #print(f"{current} -> {to} (distance: {distance})")
  return distance

def get_total_distance(robot_program: list, current: chr) -> int:
  total_distance = 0
  for next_stop in robot_program:
    total_distance += get_distance(current, next_stop)
    current = next_stop
  return total_distance

print(f"Total distance: {get_total_distance(robot_program, start)}")

# Part 2
# For 'r' start it is: ['r', 'v', 'b', 'g', 'y', 'o']
def calculate_longest_distances_list(current: chr) -> list:
  distances = []
  for i in range(waypoints.index(current), -1, -1):
    distances.append(waypoints[i])
  for i in range(len(waypoints) - 1, waypoints.index(current), -1):
    distances.append(waypoints[i])
  return distances

rearranged = []
distances = calculate_longest_distances_list(start)
while robot_program:
  for max_station in distances:
    if robot_program.__contains__(max_station):
      robot_program.remove(max_station)
      rearranged.append(max_station)
      break

print(f"Max total distance of rearranged program: {get_total_distance(rearranged, start)}")
