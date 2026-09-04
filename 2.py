<<<<<<< HEAD
def fn(n):
    if n <= 2:
        return n - 1
    else:
        return fn(n-1) + fn(n-2)

try:
    num = int(input("Enter a number : "))
    if num > 0:
        print(f'fn({num}) = {fn(num)}')
    else:
        print("Input should be greater than 0")
except ValueError:
    print("Try with numeric value")

# Program 2: Binary to Decimal & Octal to Hexadecimal
def bin2Dec(val):
    return int(val, 2)

def oct2Hex(val):
    dval = int(val, 8)
    return hex(dval)

try:
    num1 = input("Enter a binary number : ")
    print(bin2Dec(num1))
except ValueError:
    print("Invalid literal in input with base 2")

try:
    num2 = input("Enter a octal number : ")
    print(oct2Hex(num2))
except ValueError:
=======
def fn(n):
    if n <= 2:
        return n - 1
    else:
        return fn(n-1) + fn(n-2)

try:
    num = int(input("Enter a number : "))
    if num > 0:
        print(f'fn({num}) = {fn(num)}')
    else:
        print("Input should be greater than 0")
except ValueError:
    print("Try with numeric value")

# Program 2: Binary to Decimal & Octal to Hexadecimal
def bin2Dec(val):
    return int(val, 2)

def oct2Hex(val):
    dval = int(val, 8)
    return hex(dval)

try:
    num1 = input("Enter a binary number : ")
    print(bin2Dec(num1))
except ValueError:
    print("Invalid literal in input with base 2")

try:
    num2 = input("Enter a octal number : ")
    print(oct2Hex(num2))
except ValueError:
>>>>>>> d1f03595d9ef259d5fa5c201d76a15df9068a701
    print("Invalid literal in input with base 8")