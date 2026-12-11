import ast
d1=ast.literal_eval(input())
d2=ast.literal_eval(input())
d3=d1.copy()
for i in d3:
  if i in d2:
    d3.remove(i)
c=d2+d3
print(sorted(c))