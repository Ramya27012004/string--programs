s="aaaabbbccccc"
res=" "
count=1
ind=0
while ind!=len(s)-1:
    if s[ind]==s[ind+1]:
        count+=1
    else:
        res=res+str(count)+s[ind]
        count=1
    ind+=1
res=res+str(count)+s[ind]
print(res)
#for loop
s="aaaabbbcccddd"
res=' '
count=1
for ind in range(0,len(s)-1):
    if s[ind]==s[ind+1]:
        count+=1
    else:
        res=res+str(count)+s[ind]
        count=1
res=res+str(count)+s[ind]
print(res)