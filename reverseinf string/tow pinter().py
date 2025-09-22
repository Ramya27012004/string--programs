s="malayalam"
for ind in range(1,len(s)//2+1):
    if s[ind]!=s[-(ind+1)]:
        print('not palindrome')
        break
    else:
        print("pailndrome")
#while loop
s='madam'
ind=0
while ind!=len(s):
    if s[ind]!=s[-(ind+1)]:
        print("not palindrome")
        break
    else:
        print("palindrome")
    ind+=1