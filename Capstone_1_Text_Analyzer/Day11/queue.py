'''from collections import deque
q=deque()
q.append(10)
q.append(20)
q.append(30)
print(q.popleft())#deque
print(q[0])#peek'''
def enqueue(value):
    if size==len(queue):
        return True
        rear +=1
        size+=1
        queue[real]=value
        def dequeue():
            if size==0:
                return False
            front+=1
            return True
        def peek():
            return queue[front]
