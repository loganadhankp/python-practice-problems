m =[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for i in range(len(m)):
    for j in range(i+1,len(m)):
        temp=m[i][j] #2 #3
        m[i][j]=m[j][i] #4 
        m[j][i]=temp #2 
#for a in m:
#a.reverse()
#print(m)#
for i in range(len(m)):
    st=0
    en=len(m)-1
    while st<en:
        temp=m[i][st]
        m[i][st]=m[i][en]
        m[i][en]=temp
        st+=1
        en-=1
print(m)

        

