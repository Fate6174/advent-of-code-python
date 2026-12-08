from utils.api import get_input
import re

input_str = get_input(8)
# input_str = '''Seed: abcde
# Password start: 60
# Password length: 8'''

# WRITE YOUR SOLUTION HERE

regex = re.fullmatch(r'''Seed: (.+)
Password start: (\d+)
Password length: (\d+)''', input_str)
assert regex
seed, start, length = regex.groups()
start = int(start)
length = int(length)

# naive for part 1
idx = 0
s = seed
while len(s) < int(start) + int(length):
    s = s + s[idx:2*idx+1][::-1]
    idx += 1

out = s[start-1:start-1+length]
print(f'Password: {out}')

# clever for part 2
start = start + 100000000000000
def find_idx(n: int, length: int):
    if n <= length:
        return n
    else:
        k = int(0.5 * (1 + (1 + 8 * (n - length - 1)) ** 0.5))
        m = n - length - ((k-1) * k) // 2
        assert 0 <= m <= k
        return find_idx(2*k - m, length)

out = ''.join(seed[find_idx(i, len(seed))-1] for i in range(start, start+length))
print(f'Password: {out}')