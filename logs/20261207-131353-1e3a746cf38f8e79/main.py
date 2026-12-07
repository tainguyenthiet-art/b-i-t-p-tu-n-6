def is_perfect_number(x:int) -> bool:
    s=0
    for i in range(1,x):
      if x % i == 0:
        s=s+i
    if x == s:
      return True
    else:
      return False
x=int(input())
print(is_perfect_number(x))