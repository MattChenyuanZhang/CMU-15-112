#################################################
# hw2.py
# name:
# andrew id:
#################################################

import cs112_f22_week2_linter
import math

#################################################
# Helper functions
#################################################

def almostEqual(d1, d2, epsilon=10**-7): #helper-fn
    # note: use math.isclose() outside 15-112 with Python version 3.5 or later
    return (abs(d2 - d1) < epsilon)

import decimal
def roundHalfUp(d): #helper-fn
    # Round to nearest with ties going away from zero.
    rounding = decimal.ROUND_HALF_UP
    # See other rounding options here:
    # https://docs.python.org/3/library/decimal.html#rounding-modes
    return int(decimal.Decimal(d).to_integral_value(rounding=rounding))

#################################################
# Functions for you to write
#################################################
def digitCount(n):
    n = abs(n)
    count = 0
    if n == 0:
        return 1
    while n > 0:
      count += 1
      n = n // 10
    return count

def hasConsecutiveDigits(n):
    if n == 0: return 0
    n = abs(n)
    while n > 0:
        rightDigit = n % 10
        n //= 10
        leftDigit = n % 10
        if leftDigit == rightDigit:
            return True       
    return 0

def isPalindromicNumber(n):
    digitNumber = digitCount(n)
    i = 1
    while i <= digitNumber / 2:
        leftithDigit = (n // (10 ** (i - 1))) - ((n // (10 ** i)) * 10)
        rightithDigit = ((n // (10 ** (digitNumber - i))) - 
        ((n // (10 ** (digitNumber - i + 1))) * 10))
        if leftithDigit != rightithDigit:
            return 0
        i += 1
    return 1

def isPrime(n):
    if (n < 2):
        return False
    for factor in range(2,n):
        if (n % factor == 0):
            return False
    return True

def nthPalindromicPrime(n):
    count = 0
    PalindromicPrime = 2
    while count < n:
        PalindromicPrime += 1
        if (isPrime(PalindromicPrime) == 1 and
           isPalindromicNumber(PalindromicPrime) == 1):
            count += 1
    return PalindromicPrime

def mostFrequentDigit(n):
    n = abs(n)
    digitNumber = digitCount(n)
    MaxFrenquency = 0
    for digit in range(0, 10):
        Frenquency = 0
        for number in range(0, digitNumber):
            numberdigit = ((n // (10 ** number)) - 
                           ((n // (10 ** (number + 1))) * 10))
            if digit == numberdigit:
                Frenquency += 1
        if Frenquency > MaxFrenquency:
            MaxFrenquency = Frenquency
            FrequentestDigit = digit
    return FrequentestDigit

def findZeroWithBisection(f, x0, x1, epsilon):
    if (f(x0) * f(x1)) >= 0:
        return None
    while x1 - x0 >= epsilon:
        xmid = (x1 + x0) / 2
        if f(xmid) * f(x0) < 0:
            x1 = xmid
        else:
            x0 = xmid
    return (x1 + x0) / 2

def carrylessAdd(x, y):
    digitNumberx = digitCount(x)
    digitNumbery = digitCount(y)
    count = 1
    countdigit = 0
    while count <= max(digitNumberx, digitNumbery):
        countdigitx = (x // (10 ** (count - 1))) - (x // (10 ** count)) * 10
        countdigity = (y // (10 ** (count - 1))) - (y // (10 ** count)) * 10
        countdigit += ((countdigitx + countdigity) % 10) * (10 ** (count -1))
        count += 1
    return countdigit

def longestDigitRun(n):
    n = abs(n)
    digitNumber = digitCount(n)
    count = 1
    longestlength = 1
    longestdigit = n - ((n // 10) * 10)
    while count < digitNumber:
        digitcurrent = (n // (10 ** (count - 1))) - (n // (10 ** count)) * 10
        digitnext = (n // (10 ** count)) - (n // (10 ** (count + 1))) * 10
        count += 1
        length = 1
        while digitcurrent == digitnext:
            length += 1
            if length > longestlength:
                longestlength = length
                longestdigit = digitnext
            elif length == longestlength and longestdigit > digitnext:
                longestdigit = digitnext
            digitcurrent = ((n // (10 ** (count - 1))) - 
                            (n // (10 ** count)) * 10)
            digitnext = ((n // (10 ** count)) - 
                         (n // (10 ** (count + 1))) * 10)
            count += 1
    return longestdigit

# 中文版
def playPig():
    import random
    print('让我们一起来玩这个游戏吧！')
    score1 = 0
    score2 = 0
    round = 1
    while max(score1, score2) < 100:
        print('轮数', end='')
        print(round, end='')
        print(': 开始!')
        # player1's turn starts!
        print('玩家1: ', end='')
        rollresults = 0
        while True:
           decision1 = input('投掷还是停止?')
           while decision1 != '投掷' and decision1 !='停止':
               print('你必须选择投掷还是停止!')
               decision1 = input('投掷还是停止?')
           if decision1 == '停止':
            print('你的回合总分数:', rollresults)
            break
           dice = random.randint(1,6)
           print('你投出了', dice, '!')           
           if dice == 1:
               print('很不幸，你的回合被跳过了！')
               rollresults = 0
               break
           else:
               rollresults += dice
           print('你的回合总分数:', rollresults)
        score1 += rollresults
        print('回合', end='')
        print(round, end='')
        print(': 玩家1得到', rollresults, ', 总分:', score1)
        # player2's turn starts!
        print('玩家2: ', end='')
        rollresults = 0
        while True:
           decision2 = input('投掷还是停止?')
           while decision2 != '投掷' and decision2 !='停止':
               print('你必须选择投掷还是停止!')
               decision2 = input('投掷还是停止?')
           if decision2 == '停止':
            print('你的回合总分数:', rollresults)
            break
           dice = random.randint(1,6)
           print('你投出了', dice, '!')           
           if dice == 1:
               print('很不幸，你的回合被跳过了！')
               rollresults = 0
               break
           else:
               rollresults += dice
           print('你的回合总分数:', rollresults)
        score2 += rollresults
        print('回合', end='')
        print(round, end='')
        print(': 玩家2得到', rollresults, ', 总分:', score2)
        round += 1

    if score1 > score2:
        winner = '玩家1'
    else:
        winner = '玩家2'
    return print(winner, '获胜啦!')

# English edition
#def playPig():
    import random
    score1 = 0
    score2 = 0
    round = 1
    while max(score1, score2) < 100:
        print('round', end='')
        print(round, end='')
        print(': starts!')
        # player1's turn starts!
        print('player1: ', end='')
        rollresults = 0
        while True:
           decision1 = input('roll or hold?')
           while decision1 != 'roll':
            if decision1 == 'hold':
               break
            else:
               print('you must choose roll or hold!')
               decision1 = input('roll or hold?')
           
           dice = random.randint(1,6)
           print('you roll a dice of', dice, '!')           
           if dice == 1:
               print('Unfortunately, your trun has been skiped!')
               rollresults = 0
               break
           else:
               rollresults += dice
           print('your turn total:', rollresults)
        score1 += rollresults
        print('round', end='')
        print(round, end='')
        print(': player1 got', rollresults, ', total score:', score1)
        # player2's turn starts!
        print('player2: ', end='')
        rollresults = 0
        while True:
           decision2 = input('roll or hold?')
           while decision2 != 'roll':
            if decision2 == 'hold':
               break
            else:
               print('you must choose roll or hold!')
               decision2 = input('roll or hold?')
           
           dice = random.randint(1,6)
           print('you roll a dice of', dice, '!')
           if dice == 1:
               print('Unfortunately, your trun has been skiped!')
               rollresults = 0
               break
           else:
               rollresults += dice
           print('your turn total:', rollresults)
        score2 += rollresults
        print('round', end='')
        print(round, end='')
        print(': player2 got', rollresults, ', total score:', score2)
        round += 1

         

    if score1 > score2:
        winner = 'player1'
    else:
        winner = 'player2'
    return print(winner, 'wins!')

#################################################
# Bonus/Optional
#################################################

def bonusCarrylessMultiply(x1, x2):
    digitNumber = 0
    FinalResults = 0
    while x2 > 0:
        digit = x2 % 10
        computeResults = x1        
        for i in range(1, digit):
            computeResults = carrylessAdd(computeResults, x1) 
        resultwithNumber = computeResults * (10 ** digitNumber)
        FinalResults = carrylessAdd(resultwithNumber, FinalResults)
        digitNumber += 1  
        x2 //= 10
    return FinalResults

############################
# bonus: integerDataStructures
############################

def intCat(n, m): pass
def lengthEncode(value): pass
def lengthDecode(encoding): pass
def lengthDecodeLeftmostValue(encoding): pass
def newIntList(): pass
def intListLen(intList): pass
def intListGet(intList, i): pass
def intListSet(intList, i, value): pass
def intListAppend(intList, value): pass
def intListPop(intList): pass
def newIntSet(): pass
def intSetAdd(intSet, value): pass
def intSetContains(intSet, value): pass
def newIntMap(): pass
def intMapGet(intMap, key): pass
def intMapContains(intMap,key): pass
def intMapSet(intMap, key, value): pass
def newIntFSM(): pass
def isAcceptingState(fsm, state): pass
def addAcceptingState(fsm, state): pass
def setTransition(fsm, fromState, digit, toState): pass
def getTransition(fsm, fromState, digit): pass
def accepts(fsm, inputValue): pass
def states(fsm, inputValue): pass
def encodeString(s): pass
def decodeString(intList): pass

#################################################
# Test Functions
#################################################

def testDigitCount():
    print('Testing digitCount()...', end='')
    assert(digitCount(3) == 1)
    assert(digitCount(33) == 2)
    assert(digitCount(3030) == 4)
    assert(digitCount(-3030) == 4)
    assert(digitCount(0) == 1)
    print('Passed!')

def testHasConsecutiveDigits():
    print('Testing hasConsecutiveDigits()...', end='')
    assert(hasConsecutiveDigits(0) == False)
    assert(hasConsecutiveDigits(123456789) == False)
    assert(hasConsecutiveDigits(1212) == False)
    assert(hasConsecutiveDigits(1212111212) == True)
    assert(hasConsecutiveDigits(33) == True)
    assert(hasConsecutiveDigits(-1212111212) == True)
    print('Passed!')

def testIsPalindromicNumber():
    print('Testing isPalindromicNumber()...', end='')
    assert isPalindromicNumber(0) == True
    assert isPalindromicNumber(4) == True
    assert isPalindromicNumber(10) == False
    assert isPalindromicNumber(101) == True
    assert isPalindromicNumber(1001) == True
    assert isPalindromicNumber(10010) == False
    print('Passed!')


def testNthPalindromicPrime():
    print('Testing nthPalindromicPrime()...', end='')
    assert nthPalindromicPrime(0) == 2
    assert nthPalindromicPrime(4) == 11
    assert nthPalindromicPrime(10) == 313
    assert nthPalindromicPrime(15) == 757
    assert nthPalindromicPrime(20) == 10301
    print('Passed!')

def testMostFrequentDigit():
    print('Testing mostFrequentDigit()...', end='')
    assert mostFrequentDigit(0) == 0
    assert mostFrequentDigit(1223) == 2
    assert mostFrequentDigit(12233) == 2
    assert mostFrequentDigit(-12233) == 2
    assert mostFrequentDigit(1223322332) == 2
    assert mostFrequentDigit(123456789) == 1
    assert mostFrequentDigit(1234567789) == 7
    assert mostFrequentDigit(1000123456789) == 0
    print('Passed!')

def testFindZeroWithBisection():
    print('Testing findZeroWithBisection()... ', end='')
    def f1(x): return x*x - 2 # root at x=sqrt(2)
    x = findZeroWithBisection(f1, 0, 2, 0.000000001)
    assert(almostEqual(x, 1.41421356192))   
    def f2(x): return x**2 - (x + 1)  # root at x=phi
    x = findZeroWithBisection(f2, 0, 2, 0.000000001)
    assert(almostEqual(x, 1.61803398887))
    def f3(x): return x**5 - 2**x # f(1)<0, f(2)>0
    x = findZeroWithBisection(f3, 1, 2, 0.000000001)
    assert(almostEqual(x, 1.17727855081))
    print('Passed!')

def testCarrylessAdd():
    print('Testing carrylessAdd()... ', end='')
    #print(carrylessAdd(1, 11))
    assert(carrylessAdd(785, 376) == 51)
    assert(carrylessAdd(0, 376) == 376)
    assert(carrylessAdd(785, 0) == 785)
    assert(carrylessAdd(30, 376) == 306)
    assert(carrylessAdd(785, 30) == 715)
    assert(carrylessAdd(12345678900, 38984034003) == 40229602903)
    print('Passed!')

def testLongestDigitRun():
    print('Testing longestDigitRun()... ', end='')
    assert(longestDigitRun(117773732) == 7)
    assert(longestDigitRun(-677886) == 7)
    assert(longestDigitRun(5544) == 4)
    assert(longestDigitRun(1) == 1)
    assert(longestDigitRun(0) == 0)
    assert(longestDigitRun(22222) == 2)
    assert(longestDigitRun(111222111) == 1)
    print('Passed!')

def testPlayPig():
    print('** Note: You need to manually test playPig()')
    playPig()

def testBonusCarrylessMultiply():
    print("Testing bonusCarrylessMultiply()...", end="")
    assert(bonusCarrylessMultiply(643, 59) == 417)
    assert(bonusCarrylessMultiply(6412, 387) == 807234)
    print("Passed!")

# Integer Data Structures

def testLengthEncode():
    print('Testing lengthEncode()...', end='')
    assert(lengthEncode(789) == 113789)
    assert(lengthEncode(-789) == 213789)
    assert(lengthEncode(1234512345) == 12101234512345)
    assert(lengthEncode(-1234512345) == 22101234512345)
    assert(lengthEncode(0) == 1110)
    print('Passed!')

def testLengthDecodeLeftmostValue():
    print('Testing lengthDecodeLeftmostValue()...', end='')
    assert(lengthDecodeLeftmostValue(111211131114) == (2, 11131114))
    assert(lengthDecodeLeftmostValue(112341115) == (34, 1115))
    assert(lengthDecodeLeftmostValue(111211101110) == (2, 11101110))
    assert(lengthDecodeLeftmostValue(11101110) == (0, 1110))
    print('Passed!')

def testLengthDecode():
    print('Testing lengthDecode()...', end='')
    assert(lengthDecode(113789) == 789)
    assert(lengthDecode(213789) == -789)
    assert(lengthDecode(12101234512345) == 1234512345)
    assert(lengthDecode(22101234512345) == -1234512345)
    assert(lengthDecode(1110) == 0)
    print('Passed!')

def testIntList():
    print('Testing intList functions...', end='')
    a1 = newIntList()
    assert(a1 == 1110) # length = 0, list = []
    assert(intListLen(a1) == 0)
    assert(intListGet(a1, 0) == 'index out of range')

    a1 = intListAppend(a1, 42)
    assert(a1 == 111111242) # length = 1, list = [42]
    assert(intListLen(a1) == 1)
    assert(intListGet(a1, 0) == 42)
    assert(intListGet(a1, 1) == 'index out of range')
    assert(intListSet(a1, 1, 99) == 'index out of range')

    a1 = intListSet(a1, 0, 567)
    assert(a1 == 1111113567) # length = 1, list = [567]
    assert(intListLen(a1) == 1)
    assert(intListGet(a1, 0) == 567)

    a1 = intListAppend(a1, 8888)
    a1 = intListSet(a1, 0, 9)
    assert(a1 == 111211191148888) # length = 2, list = [9, 8888]
    assert(intListLen(a1) == 2)
    assert(intListGet(a1, 0) == 9)
    assert(intListGet(a1, 1) == 8888)

    a1, poppedValue = intListPop(a1)
    assert(poppedValue == 8888)
    assert(a1 == 11111119) # length = 1, list = [9]
    assert(intListLen(a1) == 1)
    assert(intListGet(a1, 0) == 9)
    assert(intListGet(a1, 1) == 'index out of range')

    a2 = newIntList()
    a2 = intListAppend(a2, 0)
    assert(a2 == 11111110)
    a2 = intListAppend(a2, 0)
    assert(a2 == 111211101110)
    print('Passed!')

def testIntSet():
    print('Testing intSet functions...', end='')
    s = newIntSet()
    assert(s == 1110) # length = 0
    assert(intSetContains(s, 42) == False)
    s = intSetAdd(s, 42)
    assert(s == 111111242) # length = 1, set = [42]
    assert(intSetContains(s, 42) == True)
    s = intSetAdd(s, 42) # multiple adds --> still just one
    assert(s == 111111242) # length = 1, set = [42]
    assert(intSetContains(s, 42) == True)
    print('Passed!')

def testIntMap():
    print('Testing intMap functions...', end='')
    m = newIntMap()
    assert(m == 1110) # length = 0
    assert(intMapContains(m, 42) == False)
    assert(intMapGet(m, 42) == 'no such key')
    m = intMapSet(m, 42, 73)
    assert(m == 11121124211273) # length = 2, map = [42, 73]
    assert(intMapContains(m, 42) == True)
    assert(intMapGet(m, 42) == 73)
    m = intMapSet(m, 42, 98765)
    assert(m == 11121124211598765) # length = 2, map = [42, 98765]
    assert(intMapGet(m, 42) == 98765)
    m = intMapSet(m, 99, 0)
    assert(m == 11141124211598765112991110) # length = 4, 
                                            # map = [42, 98765, 99, 0]
    assert(intMapGet(m, 42) == 98765)
    assert(intMapGet(m, 99) == 0)
    print('Passed!')

def testIntFSM():
    print('Testing intFSM functions...', end='')
    fsm = newIntFSM()
    assert(fsm == 111211411101141110) # length = 2, 
                                      # [empty stateMap, empty startStateSet]
    assert(isAcceptingState(fsm, 1) == False)

    fsm = addAcceptingState(fsm, 1)
    assert(fsm == 1112114111011811111111)
    assert(isAcceptingState(fsm, 1) == True)

    assert(getTransition(fsm, 0, 8) == 'no such transition')
    fsm = setTransition(fsm, 4, 5, 6)
    # map[5] = 6: 111211151116
    # map[4] = (map[5] = 6):  111211141212111211151116
    assert(fsm == 1112122411121114121211121115111611811111111)
    assert(getTransition(fsm, 4, 5) == 6)

    fsm = setTransition(fsm, 4, 7, 8)
    fsm = setTransition(fsm, 5, 7, 9)
    assert(getTransition(fsm, 4, 5) == 6)
    assert(getTransition(fsm, 4, 7) == 8)
    assert(getTransition(fsm, 5, 7) == 9)

    fsm = newIntFSM()
    assert(fsm == 111211411101141110) # length = 2, 
                                      # [empty stateMap, empty startStateSet]
    fsm = setTransition(fsm, 0, 5, 6)
    # map[5] = 6: 111211151116
    # map[0] = (map[5] = 6):  111211101212111211151116
    assert(fsm == 111212241112111012121112111511161141110)
    assert(getTransition(fsm, 0, 5) == 6)

    print('Passed!')

def testAccepts():
    print('Testing accepts()...', end='')
    fsm = newIntFSM()
    # fsm accepts 6*7+8
    fsm = addAcceptingState(fsm, 3)
    fsm = setTransition(fsm, 1, 6, 1) # At state 1, receive 6, move to state 1
    fsm = setTransition(fsm, 1, 7, 2) # At state 1, receive 7, move to state 2
    fsm = setTransition(fsm, 2, 7, 2) # At state 1, receive 7, move to state 2
    fsm = setTransition(fsm, 2, 8, 3) # At state 1, receive 8, move to state 3
    assert(accepts(fsm, 78) == True)
    assert(states(fsm, 78) == 1113111111121113) # length = 3, list = [1,2,3]
    assert(accepts(fsm, 678) == True)
    assert(states(fsm, 678) == 11141111111111121113) # length = 4, 
                                                     # list = [1,1,2,3]

    assert(accepts(fsm, 5) == False)
    assert(accepts(fsm, 788) == False)
    assert(accepts(fsm, 67) == False)
    assert(accepts(fsm, 666678) == True)
    assert(accepts(fsm, 66667777777777778) == True)
    assert(accepts(fsm, 7777777777778) == True)
    assert(accepts(fsm, 666677777777777788) == False)
    assert(accepts(fsm, 77777777777788) == False)
    assert(accepts(fsm, 7777777777778) == True)
    assert(accepts(fsm, 67777777777778) == True)
    print('Passed!')

def testEncodeDecodeStrings():
    print('Testing encodeString and decodeString...', end='')
    assert(encodeString('A') == 111111265) # length = 1, str = [65]
    assert(encodeString('f') == 1111113102) # length = 1, str = [102]
    assert(encodeString('3') == 111111251) # length = 1, str = [51]
    assert(encodeString('!') == 111111233) # length = 1, str = [33]
    assert(encodeString('Af3!') == 1114112651131021125111233) # length = 4, 
                                                          # str = [65,102,51,33]
    assert(decodeString(111111265) == 'A')
    assert(decodeString(1114112651131021125111233) == 'Af3!')
    assert(decodeString(encodeString('WOW!!!')) == 'WOW!!!')
    print('Passed!')

def testIntegerDataStructures():
    testLengthEncode()
    testLengthDecode()
    testLengthDecodeLeftmostValue()
    testIntList()
    testIntSet()
    testIntMap()
    testIntFSM()
    testAccepts()
    testEncodeDecodeStrings()

#################################################
# testAll and main
#################################################

def testAll():
    # comment out the tests you do not wish to run!
    testDigitCount()
    testHasConsecutiveDigits()
    testIsPalindromicNumber()
    testNthPalindromicPrime()   
    testMostFrequentDigit()
    testFindZeroWithBisection()
    testCarrylessAdd()
    testLongestDigitRun()
    #testPlayPig()

    # Bonus:
    testBonusCarrylessMultiply()
    # testIntegerDataStructures()

def main():
    cs112_f22_week2_linter.lint()
    testAll()

if __name__ == '__main__':
    main()
