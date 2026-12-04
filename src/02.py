from utils.api import get_input

input_str = get_input(2)
# input_str = 'rybryb'

# WRITE YOUR SOLUTION HERE
cycle = 'roygbv' * 2
dist_dict = {}
for i in range(6):
    for j in range(i+1, i+7):
        dist_dict[cycle[i], cycle[j]] = j - i

state = 'r'
out = 0
for target in input_str:
    out += dist_dict[state, target]
    state = target

print(f'Distance travelled 1: {out}')

state = 'r'
out = 0
while input_str:
    out += input_str.count(state) * 6
    input_str = input_str.replace(state, '')
    if input_str:
        max_dist = 0
        target = state
        for c in cycle:
            if dist_dict[state, c] > max_dist and c in input_str:
                target = c
                max_dist = dist_dict[state, c]
        out += max_dist - 6
        state = target

print(f'Distance travelled 2: {out}')