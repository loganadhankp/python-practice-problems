a="Icecream"
b="AEIOUaeiou"
c=""
d=[]
for i in range(len(a)):
    if a[i] in b:
        c+=a[i]
        d.append(i)
e=c[::-1]
a=list(a)
for i in range(len(d)):
    a[d[i]]=e[i]
a="".join(a)
print(a)
print(c)
print(d)
print(e)
    
