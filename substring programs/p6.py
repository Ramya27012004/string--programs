s="racecar"
for si in range(0,len(s)):
    for ei in range(si+1,len(s)+1):
        word=s[si:ei]
        res=''
        for ch in word:
            if ch not in res:
                res=res+ch
        print(res)