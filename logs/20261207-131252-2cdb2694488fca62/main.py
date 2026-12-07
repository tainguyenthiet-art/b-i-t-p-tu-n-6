def factorial(n: int) -> int:
    if n == 0:
      return 1
    else:
      x=1
      for i in range(1,n+1):
        x=x*i
      return x

n = int(input())
print(factorial(n))