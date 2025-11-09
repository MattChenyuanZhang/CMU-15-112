def countMatches(A,B):
    count = 0 
    for i in range(len(A)):
        if A[i] == B[i]:
            count += 1
    return count

def gradeQuiz(spec):
    grade = ''
    key = ''
    for line in spec.splitlines():
        if key == '':
            key = line.split(': ')[1]
            grade += 'GRADEBOOK'
            continue
        studentAnswer = line.split(': ')[1]
        studentGrade = countMatches(studentAnswer, key)
        studentGrade = str(studentGrade)
        totalGrade = str(len(key))
        grade += ('\n' + line.split(': ')[0] + ': ' + studentGrade
                  + '/' + totalGrade)
    grade += '\n'
    return grade




spec = '''KEY: AB
Ann: AB
Bob: BB
Carl: AA'''
result = '''GRADEBOOK
Ann: 2/2
Bob: 1/2
Carl: 1/2
'''
assert(gradeQuiz(spec) == result)
spec = '''KEY: ACAB
Ann: ACAB
Bob: EEEE
Carl: ACAA
Daniel: ABBE'''
result = '''GRADEBOOK
Ann: 4/4
Bob: 0/4
Carl: 3/4
Daniel: 1/4
'''
assert(gradeQuiz(spec) == result)
print('passed!')

def bonusCt1():
    uu = ('inches,feet,yards,'+
         'miles,hours,days,months,years')
    k = 0
    for c in 'aeiou': k = max(k, uu.count(c))
    def u(i):
      while i > 0:
        for u in (uu.split(',')):
            i -= 1
            if not i: return u
    d = False
    for p in range(1, k):
        n = 7 * 2**p
        s = u(p)[3-p] + u(p)
        t = f'{n}-{s}'
        if d: return t
        d = 'yy' in t
print(bonusCt1())

def bonusCt2(n):
# Hint: int(s, b) converts s (a number written in
# base-b) to an int.
# This uses try/except, which we have not yet learned,
# but you should be able to figure out what it does!
# (It has something to do with runtime errors...)
    t = 0
    while n:
        try:
            t += 1
            print(f't = {t}, n = {n}')
            z = int(str(t), 2)
            n -= 1
        except:
            pass
    return t

print(bonusCt2(5))
