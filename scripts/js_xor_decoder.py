def true_if_1(a):
    return a == "1"

def xor(a, b):
    return (a or b) and not (a and b)

def boolean_to_bit(a):
    return "1" if a else "0"

def xor_binary_strings(str1, str2):
    result = ""
    for i in range(len(str1)):
        result += boolean_to_bit(
            xor(
                true_if_1(str1[i]),
                true_if_1(str2[i])
            )
        )
    return result

def binary_to_decimal(bits: str) -> int:
    res = 0
    for i in range(8):
        power = 7 - i
        res += (2 ** power) * int(bits[i])
    return res

def convert_binary_to_string(binary_string: str) -> str:
    res = ""
    i = 0
    while i < len(binary_string):
        byte = binary_string[i:i+8]
        if len(byte) < 8:
            break
        res += chr(binary_to_decimal(byte))
        i += 8
    return res

if __name__ == '__main__':
    str1 = "<bytes>"
    str2 = "<bytes>"

    res = convert_binary_to_string(xor_binary_strings(str1, str2))
    
    with open('restored_from_2_strings.js', 'w') as f:
        f.write(res)
