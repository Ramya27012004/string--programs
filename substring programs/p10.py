s='we will attend mock'
word=''
l=[]
for ch in s:
    if ch==' ':
        l=[word]+l
        word=''
    else:
        word=ch+word
l=[word]+l
print(l)