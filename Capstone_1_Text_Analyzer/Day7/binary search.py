'''nums=[20,30,5,9,3,4,8,90]
target=9
for i in range(len(nums)):
    nums=target
    print(nums)
low=3
high=90
mid=(low+high)//2
print(mid)

def h():
    for i in range(3):
        return 4
print(h())

def h():
    for i in range(7):
        print(i)
        #break
       # pass
        #continue
result=(h())
print(result)'''
class solution:
    def search(self, nums: list[int], target: int) -> int:
        left=0
        right=len(nums)-1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
