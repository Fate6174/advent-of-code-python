from utils.api import get_input

input_str = get_input(3)
# input_str = '''#.#.#
# .....
# #.#.#
# .....
# #.#.#'''
# print(input_str)

# WRITE YOUR SOLUTION HERE

trees = {(i,j) for i, row in enumerate(input_str.splitlines()) for j, cell in enumerate(row) if cell == '#'}

out = 0
for i, j in trees:
    for k, l in trees:
        if k == i and l > j and (i+l-j, j) in trees and (i+l-j, l) in trees:
            out += 1

print(f'Number of squares 1: {out}')

out = 0
for i, j in trees:
    for k, l in trees:
        if k >= i and l > j and (i+l-j, j+i-k) in trees and (l+k-j, l+i-k) in trees:
            out += 1

print(f'Number of squares 2: {out}')