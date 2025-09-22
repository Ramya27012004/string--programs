s='A@5Bc$28w'
res=" "
for ch in s:
    if not(("a"<=ch<="z")or("A"<=ch<="Z")or( "0"<=ch<="9")):
        res+=ch
print(res)