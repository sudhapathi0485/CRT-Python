'''fruits=['apple','banana','cherry']
cars=['ford','bmw','volvo']
fruits.extend(cars)
print(fruits)
fruits+=cars
print(fruits)
nums=[1,2,3]
nums.append(4)
x=nums.copy()
print(nums)
nums.clear()
print(nums,x)
print(x.count(1))
nums=[1,1,1,1,2,3,4,5]
a=int(input(nums))
print(a)
#sum of all numbers
nums=[1,1,1,1,2,3,4,5]
nums=input()
s="0"
for i in nums:
    if i.isdigit():
        s+=i
print(s)
nums=[1,1,1,1,2,3,4,5]
nums=input()
s=0
for i in nums:
    if i.isdigit():
        s+= int(i)
print(s)
product of all numbers
nums=input()
s=2
for i in nums:
    if i.isdigit():
        s*= int(i)
print(s)
#count of target ammong all numbers
nums=input("enter our input:")
t=int(input("enter ur target input:"))
c=0
for i in nums:
    if i.isdigit() and int(i)==t:
        c+=1
print(c)
nums=list(input())
#nums=input().split()
print(nums)
# sum of square all number
# square numbers
nums=input().split()
s=0
for i in nums:
    x=int(i)*int(i)
    s+=x
    print(x)
print(s)

#print all unique pair combination in the
nums=input().split(",")
for i in range(len(nums)):
    #print(nums[0],nums[i])
    for j in range(len(nums)):
        print(nums[i],nums[j])'''
nums=input().split(",")
for i in range(len(nums)):
    for j in range(len(nums)):
        print(nums[i],nums[i])



