#find min and max
'''nums=(input()).split()
print(nums)
for i in range(len(nums)):
    nums[i]=int(nums[i])
print(nums)

nums=(input()).split()
print(nums)
for i in range(len(nums)):
    nums[i]=int(nums[i])**2
    nums[i]=int(nums[i])*5
print(nums)
#multiply with even and odd
nums=input().split()
print(nums)
for i in range(len(nums)):
    nums[i]=int(nums[i])
    if i%2==0:
        print(nums[i]*2)
    else:
        print(nums[i]*3)'''
#square index
nums=list(map(int,input().split()))
for i in range(1,len(nums)):
    if i*i>len(nums):
        break
    nums[i*i]=nums[i*i]**2
print(nums)


