s='racecar'
for si in range(0,len(s)):
    for ei in  range(si+1,len(s)+1):
        word=s[si:ei]
        for ch in word:
            if word.count(ch)>1:
                break
        else:
            print(word)