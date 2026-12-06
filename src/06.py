from utils.api import get_input
import time

input_str = get_input(6)
specific_coordinates = {1: (47,30), 2: (29,59), 3: (56,35)}
target = 2026

# input_str = '''7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3'''
# specific_coordinates = {1: (11,20), 2: (10,22), 3: (12,20)}
# target = 7

# WRITE YOUR SOLUTION HERE

connections: dict[int, set[int]] = {}
for line in input_str.splitlines():
    con_from, con_to = line.split('-')
    con_from = int(con_from)
    con_to = {int(to) for to in con_to.split(',')}
    to_set = connections.setdefault(con_from, set())
    to_set.update(con_to)
    for item in con_to:
        to_set = connections.setdefault(item, set())
        to_set.add(con_from)

corner = None
for k, v in connections.items():
    if len(v) == 2:
        corner = k
        break

assert corner is not None

diagonal = [corner]
previous_neighbors = set()
while True:
    new_neighbors = connections[diagonal[-1]].difference(previous_neighbors)
    if new_neighbors:
        a, b = new_neighbors
        x, y = connections[a].intersection(connections[b])
        new_diag_elem = x if x != diagonal[-1] else y
        diagonal.append(new_diag_elem)
        previous_neighbors = new_neighbors
    else:
        break

out = diagonal[len(diagonal)//2]
print(f'Center element of grid: {out}')

a, b = connections[corner]
coordinates = {corner: (0, 0), a: (0, 1), b: (1, 0)}
counter_diag = {a, b}
while True:
    if len(counter_diag) == 0:
        break
    new_counter_diag: set[int] = set()
    for cell in counter_diag:
        unknown_neighbors = {cell2 for cell2 in connections[cell] if cell2 not in coordinates}
        for unknown_neighbor in unknown_neighbors:
            known_neighbors = {cell2 for cell2 in connections[unknown_neighbor] if cell2 in coordinates}
            if len(known_neighbors) == 1:
                a, = known_neighbors
                match coordinates[a]:
                    case x, 0: coordinates[unknown_neighbor] = (x+1, 0)
                    case 0, y: coordinates[unknown_neighbor] = (0, y+1)
            else:
                a, b = known_neighbors
                xa, ya = coordinates[a]
                xb, yb = coordinates[b]
                coordinates[unknown_neighbor] = (max(xa, xb), max(ya, yb))
            new_counter_diag.add(unknown_neighbor)
    counter_diag = new_counter_diag

a1, b1 = specific_coordinates[1]
a2, b2 = specific_coordinates[2]
a3, b3 = specific_coordinates[3]
for i in range(4):
    for j in range(2):
        # check if orientation is correct
        x1, y1 = coordinates[1]
        x2, y2 = coordinates[2]
        x3, y3 = coordinates[3]
        xt, yt = coordinates[target]
        if x2 - x1 == a2 - a1 and y2 - y1 == b2 - b1 and x3 - x2 == a3 - a2 and y3 - y2 == b3 - b2:
            offset = x1 - a1, y1 - b1
            print(f'Coordinates of cell {target}: {xt - offset[0], yt - offset[1]}')
            break
        # transpose
        coordinates[1] = y1, x1
        coordinates[2] = y2, x2
        coordinates[3] = y3, x3
        coordinates[target] = yt, xt
    # rotate
    x1, y1 = coordinates[1]
    x2, y2 = coordinates[2]
    x3, y3 = coordinates[3]
    xt, yt = coordinates[target]
    size = len(diagonal)
    coordinates[1] = y1, size - 1 - x1
    coordinates[2] = y2, size - 1 - x2
    coordinates[3] = y3, size - 1 - x3
    coordinates[target] = yt, size - 1 - xt