s='engineering'
res=' '
for ch in s:
    if ch not in res:
        res+=ch
for ch in res:
    print(f'{ch}={s.count(ch)}')
#while loop
s="ramya"
res=' '
ind=0
while ind!=len(s):
    if  s[ind] not in res:
        res=res+s[ind]
    ind+=1
for ind in res:
    print(f'{ind}={s.count(ind)}')