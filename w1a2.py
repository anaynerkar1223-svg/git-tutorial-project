s=input("Enter a string:")
ls=list(s)
w=[]
t=[]
for ch in ls:
    if ch.isalpha():
        t.append(ch)
    else:
        if t:
          p="".join(t)
          w.append(p)
          t.clear()
if t:
    w.append("".join(t))
count={}
for word in w:
    if word in count:
        count[word]+=1
    else:
        count[word]=1
print(count)


