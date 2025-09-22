s="racecar"
l=[]
for si in range(0,len(s)):
    for ei in range(si+1,len(s)+1):
        word=''
        for ch in range(si,ei):
            word=word+s[ch]
        l.append(word)
print(l)
    