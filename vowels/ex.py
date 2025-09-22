s="engineering"
res=' '
for ch in s:
    if ch in "aeiouAEIOU":
        res=res+ch
print(res)
#removing duplicates aslo
s="enginerring"
res=' '
for ch in s:
    if (ch not in res) and (ch in "aeiouAEIOU"):
        res=res+ch
print(res)