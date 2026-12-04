from utils.api import get_input
from itertools import groupby

input_str = get_input(1)
# input_str = '''57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76'''

# WRITE YOUR SOLUTION HERE
x = sorted(
    (len(list(iter)), key) for key, iter in groupby(sorted(int(line) for line in input_str.splitlines()))
)
# x = [key for key, iter in sorted(groupby(sorted(int(line) for line in input_str.splitlines())), key=lambda x: len(list(x[1])))]
out = x[-1][1] * x[-2][1] * x[-3][1]
print(f'The product of the 3 most common ids is {out}.')

out = x[0][1] * x[1][1] * x[2][1]
print(f'The product of the 3 least common ids is {out}.')