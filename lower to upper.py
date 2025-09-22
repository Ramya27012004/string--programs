s="D@R45gdGkl"
res=' '
for ch in s:
    if "a"<=ch<="z":
        res+=chr(ord(ch)-32)
    else:
        res+=ch
print(res)