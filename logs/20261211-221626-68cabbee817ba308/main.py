ds=input().split()
b={}
for i in ds:
  key, value=i.split(':', 1)
  if key not in b:
    b[key]=[]
  b[key].append(value)
print(b)