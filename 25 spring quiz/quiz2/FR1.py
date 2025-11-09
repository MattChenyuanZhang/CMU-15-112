def countDigit(n, targetDigit):
    count = 0
    while n > 0:
        singleDigit = n % 10
        n = round(n // 10)
        if singleDigit == targetDigit:
           count += 1
    return count

def sortDigit(n):
   SortedNumber = 0
   for targetDigit in range(9, -1, -1):
      times = countDigit(n, targetDigit)
      while times > 0:
        SortedNumber *= 10
        SortedNumber += targetDigit
        times -= 1
   return SortedNumber

print(sortDigit(3328492350234))

isPrime(7)