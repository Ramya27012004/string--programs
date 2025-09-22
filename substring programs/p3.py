s="racecar"
for si in range(0,len(s)):
    for ei in range(si+1,len(s)+1):
        word=s[si:ei]
        print(word[::-1])