def bonusCt2(n):
  def f(n):
   z = 0
   while n:
    n, d = n//10,n%10
    z += (d > 8)
   return int(bool(z))
  def g(n):
# This uses recursion, but this is bonus, so... :-)
   return f(n) + g(n-1) if n else 0
  return g(n)
print(bonusCt2(500))