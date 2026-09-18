nums=[3,4,5,1,12,14,13]
a=[]
for i in range(len(nums)-1):
    if nums[i]+1==nums[i+1]:
        if not a:
            a.append(nums[i])
        a.append(nums[i+1])
    elif a:
        break
b=sum(a)
while b in nums:
    b +=1
    
print(b)


nums=[3,4,5,1,12,14,13]
a=nums[0]
for i in range(1,len(nums)):
    if nums[i]+1==nums[i+1]:
        a+=nums[i+1]
    else:
        break
while a in nums:
    a+=1
print(a)
