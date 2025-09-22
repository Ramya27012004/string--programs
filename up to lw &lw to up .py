s="W3#rtP&hf6H"
res=" "
for ch in s:
    if "A"<=ch<="Z":
        res+=chr(ord(ch)+32)
    elif "a"<=ch<="z":
        res+=chr(ord(ch)-32)
    else:
        res+=ch
print(res)
