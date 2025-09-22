s='ab@EFG 8GhJ'
res=' '
for ch in s:
    if "A"<=ch<="Z":
        res=res+chr(ord(ch)+32)
    else:
        res+=ch
print(res)
