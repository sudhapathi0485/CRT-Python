'''
method-1
nums=input().split(",")
nums.reverse()
for i in range(len(nums)):
    for j in range(len(nums)):
        print(nums[i],nums[j])

method-2
nums=input().split(",")
nums=nums[::-1]
for i in range(len(nums)):
    for j in range(len(nums)):
        print(nums[i],nums[j])

#method-3
nums=input().split(",")
l=len(nums)
for i in range(1,l+1):
    print(nums[l-i])
#method-4
nums=input().split(",")
l=len(nums)
list2=[]
for i in range(1,l+1):
    list2.append(nums[l-i])
print(list2)

#palindrome program
s=input("enter a numbers:").split()
if s==s[::-1]:
    print("palindrom")
else:
    print("not palindrom")'''

# reversal pair
nums=input().split(",")
l=len(nums)
list2=[]
for i in range(1,l+1):
    list2.append(nums[l-i])
print(list2)
nums=list2 
for i in range(l):
    for j in range(i+1,l):
        print(nums[i],nums[j])
