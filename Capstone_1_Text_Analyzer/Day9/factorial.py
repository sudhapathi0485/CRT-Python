'''
def product_n(n):
    if n<=1:
        return 1
    return n*product_n(n-1)
n=int(input())
print("product:",product_n(n))


def factorial(n):
    if n==0:  #n==1
        return 1
    return n*factorial(n-1)

print(factorial(5))

def factorial(N):
    if N==1:
        return 1
    return N*factorial(N-1)
N=int(input())
print(factorial(N))'''
'''
def partition(n):
    if n==0:
        return 1
    return nums
nums=input().split()
print(partition(nums))
nums=[6,2,8,3,9,2,1]
def split(nums):
    if len(nums)<=1:
        return nums
    l=len(nums)
    left=nums[:l//2]
    right=nums[l//2:]
    print(split(left),split(right))
    return nums
(split(nums))

list=[1,3,4,6]
list1=[2,5,7,9]
merge=list+list1
merge.sort()
print(merge)

#merging to sorted list
list=[1,3,9,4,6]
list1=[2,5,7,9]
def merge_list(list,list1):
    result=[]
    i,j=0,0
    while i<len(list) and j<len(list1):
        if list[i]<=list1[j]:
            result.append(list[i])
            i+=1
        elif list[i]<=list1[j]: 
            result.append(list1[j])
            j+=1
    result.extend(list[i:])
    result.extend(list1[j:])
    #return result
R=merge_list([1,3,9,4,6],[2,5,7,9])
print(R)
'''


