'''Recursion:
Recursion is a problem-solving  techniques where a function solves a problem by calling itself on 
a smaller version of the same problem unit a stopping condition (base case) is reached.

for i in range(10,0,-1):
    print(i)
i=11

while i>10:
    
    print(10)
    print(9)
    print(8)
    print(7)
    print(6)
    print(5)
    print(4)
    print(3)
    print(2)
    print(1)
    print(0)
    break'''

'''i=20
while i>10:
    print(i-10)
    i-=1
    if i==30:
        break
i=20
while i>10:
    print(i-10)
    i-=1

def count(n):
    if n==0:
       return
    print(n)
    count(n-1)
count(10)

def hello():
    for i in range(5):
        print(i)
        if i==2:
            return
print('hello')
                                              #count(5)->5
def count(n):                                 #count(4)->4
    if n==0:                                  #count(3)->3
        return                                #count(2)->2
    print(n)                                  #count(1)->1
    count(n-1)                                #count(0)->0
count(5) 
#stack
#fabbinico '''
nums=[7,8,2,9,4]
target=9
