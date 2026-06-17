'''
stack=[]
stack.append(5)
stack.append(6)#push
print(stack)
stack.pop()
print(stack)#pop
stack.append(7)
stack.append(4)
print('stack',stack)
print(stack[-1])#peek
print(len(stack)==0)

stack=[5,7,3,8,6,2]
#t=8

for i in stack:
    #if stack.pop()==t:
        print(i,stack.pop(),stack)
stack=[3,9,8,4,3,7]      
l=len(stack)  
t=8
for i in range(l):
    if stack.pop()==t:
        print("found")
        break

class student:
    def __init__(self,name,branch,age):
        self.name=name
        self.branch=branch
        self.age=age
    def sleep(self):
        print("sleeping")
    def eat(self):
        print("eating")

std=student('sudha','ece','20')
print(std.name)
print(std.branch)
print(std.age)'''


class dog:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def dance(self):
        print("chintu is dancing")
D=dog('chintu','white')
print(D.name)
print(D.color)
D.dance()


