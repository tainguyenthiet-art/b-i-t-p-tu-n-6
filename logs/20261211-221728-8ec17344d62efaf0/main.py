ds=list(map(int, input().split()))
kq={}
for i in ds:
  if i in kq:
    kq[i]+=1
  else:
    kq[i]=1
is_prime=max(kq.values())
ans=[]
for i in kq:
  if kq[i] == is_prime:
    ans.append(i)
ans=min(ans)
print(ans)


