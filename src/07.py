from utils.api import get_input
import re
from math import lcm

input_str = get_input(7)
# input_str = '''A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B'''
# WRITE YOUR SOLUTION HERE

# Possible kind of lines in input:
# X is at 123,456
# Y is -2,+8 from X
# Z is between X and Y
eqs: list[tuple[dict[str, int], complex]] = []
for line in input_str.splitlines():
    if regex := re.fullmatch(r'(.+) is at (\d+),(\d+)', line):
        var, x, y = regex.groups()
        x, y = int(x), int(y)
        eqs.append(({var: 1}, complex(x, y)))
    elif regex := re.fullmatch(r'(.+) is ([+-]\d+),([+-]\d+) from (.+)', line):
        var1, offx, offy, var2 = regex.groups()
        offx, offy = int(offx), int(offy)
        eqs.append(({var1: 1, var2: -1}, complex(offx, offy)))
    elif regex := re.fullmatch(r'(.+) is between (.+) and (.+)', line):
        var1, var2, var3 = regex.groups()
        eqs.append(({var1: 2, var2: -1, var3: -1}, 0))
    else:
        raise ValueError()

# Gaussian elimination (forward only)
for i in range(len(eqs)):
    vars_i, b_i = eqs[i]
    var_i, coeff_i = vars_i.popitem()
    for j in range(i+1, len(eqs)):
        vars_j, b_j = eqs[j]
        if var_i in vars_j:
            coeff_j = vars_j.pop(var_i)
            coeff_lcm = lcm(coeff_i, coeff_j)
            factor_i = coeff_lcm // coeff_i
            factor_j = coeff_lcm // coeff_j
            for var in vars_j:
                vars_j[var] *= factor_j
            b_j *= factor_j
            for var, coeff in vars_i.items():
                new_coeff = vars_j.get(var, 0) - coeff * factor_i
                if new_coeff != 0:
                    vars_j[var] = new_coeff
                else:
                    vars_j.pop(var, 0)
            b_j -= b_i * factor_i
        eqs[j] = vars_j, b_j
    vars_i[var_i] = coeff_i

# Back substitution
sols: dict[str, complex] = {}
for vars_i, b_i in reversed(eqs):
    unknown_vars = [var for var in vars_i if var not in sols]
    if len(unknown_vars) == 1:
        var = unknown_vars[0]
        coeff = vars_i.pop(var)
        for var_i, coeff_i in vars_i.items():
            b_i -= sols[var_i] * coeff_i
        sols[var] = b_i / coeff # Float division necessary, since intermediate variables may have non integer coordinates

sol1 = sols['SHOVEL']
print(f'SHOVEL coordinate: {int(sol1.real)},{int(sol1.imag)}')
sol2 = sols['X']
print(f'X coordinate: {int(sol2.real)},{int(sol2.imag)}')
for var, val in sols.items():
    if float(round(val.real)) != val.real or float(round(val.imag)) != val.imag:
        print(f'Variable {var} has non integer value {val.real},{val.imag}.')