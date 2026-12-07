def hamming_distance(x:int, y:int):
  s=0
  while x > 0 and y > 0:
    if x % 2 != y % 2:
      s=s+1
      x //= 2 
      y//= 2

  return s
x, y = map(int, input().split())
print(hamming_distance(x, y))