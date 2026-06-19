
'''class Node:
    def __init__(self,data):
        self.data = data
        self.text = None
Node1=Node(10)
Node2=Node(20)
print(Node2.data)
print(Node1.data)
#node data update and address updata
class Node:
    def __init__(self,data):
        self.data = data
        self.text = None
Node1=Node(10)
Node2=Node(20)
Node1.data=30
Node1.next=Node2
Node1.next=None
print(Node1.data)

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
Node1=Node(20)
Node2=Node(70)
Node3=Node(90)
Node1.data=90
Node1.next=Node2
Node3.next=Node1
Node2.next=Node3

print(Node1.next.data)
print(Node2.next.data)
print(Node3.next.data)'''
'''
l1=[2,6,4,7,1]
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def createlist(l1):
    head=None
    temp=head
    for i in l1:
        newNode=Node(i)
        if head is None:
            head=newNode
            temp=head
        else:
            temp.next=newNode            
            temp=newNode

    return head
createlist(l1) '''

nums = [10, 20, 30] 
nums.remove(50)
