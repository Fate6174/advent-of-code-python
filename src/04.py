from utils.api import get_input

input_str = get_input(4)
# input_str = '''rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???'''

# WRITE YOUR SOLUTION HERE

def find_minimal_instruction_length(instruction: str) -> int:
    length = 1
    while True:
        minimal_instruction = {}
        success = True
        for idx, c in enumerate(instruction):
            if c != '?':
                if idx % length in minimal_instruction:
                    if minimal_instruction[idx % length] != c:
                        success = False
                        length += 1
                        break
                else:
                    minimal_instruction[idx % length] = c
        if success:
            return length

instructions = input_str.splitlines()
out = 0
for instruction in instructions:
    out += find_minimal_instruction_length(instruction)

print(f'Necessary length of instructions: {out}')

instruction = input_str.replace('\n', '')
out = find_minimal_instruction_length(instruction)

print(f'Necessary length of instruction: {out}')