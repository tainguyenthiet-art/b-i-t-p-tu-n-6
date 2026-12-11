ds=list(map(int, input().split()))
kq=[]
for i in ds:
  if i not in kq:
    kq.append(i)
print(kq)
