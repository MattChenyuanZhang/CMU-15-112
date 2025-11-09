def digitCount(x):
    Count = 0
    if x == 0:
        return 1
    x = abs(x)
    while x != 0:
        x //= 10
        Count += 1
    return Count

def isAddish(x):
    if not (type(x) == int):
      return False
    if (digitCount(x) % 3 == 0):
        k = digitCount(x) // 3
        a = x // (10 ** (2 * k))
        b = x // (10 ** k) - a * (10 ** k)
        c = x - a * (10 ** (2 * k)) - b * (10 ** k)
        if (a + b == c):
            return True
        else:
            return False
    else:
        return False 
print(digitCount(-279))
assert(isAddish(279) == True) # 2 + 7 == 9
assert(isAddish(279) == True) # 2 + 7 == 9
assert(isAddish(972) == False) # 9 + 7 != 2
assert(isAddish(127183) == True) # 12 + 71 == 83
assert(isAddish(123400011235) == True) # 1234+1 == 1235
assert(isAddish(278) == False) # 2 + 7 != 8
assert(isAddish(-279) == False) # not positive
assert(isAddish(0) == False) # not positive
assert(isAddish(279.0) == False) # not an int
assert(isAddish('279') == False) # not an int

print("passed!")                                  