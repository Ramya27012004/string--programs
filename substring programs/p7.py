s='we will attend mock'
word=''
l=[]
for ch in s:
    if ch==' ':
        l=l+[word]
        word=''
    else:
        word=word+ch
l=l+[word]
print(l)