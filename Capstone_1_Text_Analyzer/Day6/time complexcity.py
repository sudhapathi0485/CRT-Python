'''#time complexity
n=int(input())
    
for i in range(n):
    for j in range(n):
        print(i,j)
#o(1)
#o(n)
#o(n^2)


#prime numbers
def prime_factors(n):
    factors = []
    if n>5:
        factors.append(n)
        return factor
n=int(input())
print("prime numbers:",prime_factors(n)) 

# linear search

list1=[]
for i in range(1,10):
    list1.append(i)
targent=9
list2=list(range(1,10))
print(targent in list2)
for i in list2:
    if i==targent:
        print("found")
    else:
        print("not found")
'''