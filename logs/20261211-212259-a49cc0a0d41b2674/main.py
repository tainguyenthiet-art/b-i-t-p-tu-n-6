ds=list(map(int, input().split()))
kq={'positives':0, 'negatives':0, 'zeros':0}
for i in ds:
  if i > 0:
    kq['positives']+=1
  elif i < 0:
    kq['negatives']+=1
  elif i == 0:
    kq['zeros']+=1
print(kq)