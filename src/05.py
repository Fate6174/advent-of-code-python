from utils.api import get_input

input_str = get_input(5)
# input_str = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''

# WRITE YOUR SOLUTION HERE

def process(n: int, cmd: str):
    if cmd[0] == '*':
        new_n = n * int(cmd[1:])
    elif cmd[0] == '/':
        new_n = n // int(cmd[1:])
    elif cmd == 'oct':
        new_n = int(oct(n)[2:])
    elif cmd == 'bksp':
        new_n = n // 10
    elif '->' in cmd:
        cmd_from, cmd_to = cmd.split('->')
        new_n = int(str(n).replace(cmd_from, cmd_to))
    else:
        new_n = n * 10 + int(cmd)
    if new_n > 9999:
        return n
    else:
        return new_n

states = {0}
for _ in range(3):
    new_states: list[set[int]] = []
    for cmd in input_str.split():
        cmd = cmd[1:-1]
        new_states.append({process(state, cmd) for state in states})
    states = states.union(*new_states)

out = sum(states)
print(f'Sum of achievable numbers: {out}')

states = {0}
while True:
    new_states: list[set[int]] = []
    for cmd in input_str.split():
        cmd = cmd[1:-1]
        new_states.append({process(state, cmd) for state in states})
    if all(states.issuperset(s) for s in new_states):
        break
    states = states.union(*new_states)

out = sum(states)
print(f'Sum of achievable numbers: {out}')