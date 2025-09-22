s='engineering'
res=' '
for ch in s:
    if (ch not in res) and (ch not in "aeiouAEIOU"):
        res=res+ch
print(res)