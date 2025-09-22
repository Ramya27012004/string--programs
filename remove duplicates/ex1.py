s='engineering'
res=' '
for ch in s:
    if ch not in res:
        res+=ch
print(res)
#while loop
s="engineering"
res=' '
ind=0
while ind!=len(s):
    if s[ind] not in res:
        res=res+s[ind]
    ind+=1
print(res)

