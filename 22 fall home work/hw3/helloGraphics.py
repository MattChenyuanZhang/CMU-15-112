# helloGraphics.py VERSION 2.0
def largestInt(s):
    Int = None
    for word in s.split():
        if word.isalpha():
            continue
        elif Int == None:
            Int = int(word)
        elif int(word) > Int:
            Int = int(word)
    return Int
print(largestInt('1 dog and 2 cats and 0 birds'))
assert(largestInt('1 dog and 2 cats and 0 birds') == 2)
assert(largestInt('23 dogs 2 cats and 0 birds') == 23)
assert(largestInt('no dogs or cats or birds') == None)
assert(largestInt('0 dogs') == 0)
assert(largestInt('1 22 333 4444 333 22 1') == 4444)
assert(largestInt('') == None) 
print('passed!')