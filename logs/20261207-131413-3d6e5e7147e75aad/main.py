def fib(n: int) -> int:
  if n == 0:
    return 0
  else:
    f1=0
    f2=1
    for i in range(1,n+1):
      fi=f1+f2
      f1=f2
      f2=fi
    return f1

n = int(input())
print(fib(n))