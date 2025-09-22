s="racecar"
l=[]
for si in range(0,len(s)):
    for ei in range(si+1,len(s)+1):
        word=''
        for ind in range(si,ei):
            word=word+s[ind]
        # print(word)
        rev=''
        for ch in word:
            rev=ch+rev
        # print(rev)
        if rev==word:
            print(word)

