def isPrime(n):
    PossibleFactor = 2
    while PossibleFactor < n:
        if n % PossibleFactor == 0:
            return False
        PossibleFactor += 1
    return True

def nthPrimePower(n):
    Kth = 0
    NthPrimePower = 4
    while Kth < n:
        NthPrimePower += 1
        if isPrime(NthPrimePower) == True:
            continue
        for i in range(2, (NthPrimePower // 2) + 2):
            if NthPrimePower % i == 0:
                PrimeFactor = i
                break
        OtherFactor = NthPrimePower // i
        while OtherFactor >= PrimeFactor:
            if OtherFactor % PrimeFactor != 0:
                break
            elif OtherFactor // PrimeFactor == 1:
                Kth +=1
                break
            else:
                OtherFactor = round(OtherFactor // PrimeFactor)
    return NthPrimePower

# print(isPrime(67))

print(nthPrimePower(670))
isPrime(7)