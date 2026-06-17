'''nums=input().split(",")#reversal pairs
l=len(nums)
c=0
list2=[]
for i in range(l):
    for j in range(i+1,l):
        c+=1
        print(c,i,j,nums[l-i-1])
for i in range(100,3,-1):
    print(i,"hello")
for i in range(100,0,-2):
    print(i,"hello")
c=0
for j in range(5):
    for i in range(3):
        c+=1 
        print(c,j,i,"hello")'''

c=0
for j in range(17,28):
    for i in range(29,37):
        c+=1 
        print(c,i,j)