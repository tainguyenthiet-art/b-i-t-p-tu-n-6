n=list(map(int, input().split()))
a=len(n)
k=int(input())
kq=[]
for i in range(a):
  for j in range(i+1,a):
    if n[i] + n[j] == k:
      pair=(n[i], n[j])
      if pair not in kq:
        kq.append(pair)
print(sorted(kq))