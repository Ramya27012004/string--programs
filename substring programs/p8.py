s='we will attend mock'
word=''
l=[]
for ch in s:
    if ch==' ':
        l=l+[word]
        word=''
    else:
        word=ch+word
l=l+[word]
print(l)
