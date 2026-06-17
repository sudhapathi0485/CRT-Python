def BubbleSort(nums):
    L=len(nums)
    c=0
    for j in range(L):
        swapped = False
        for i in range(L-1-j):
            c+=1
            if nums[i] > nums[i+1]:
                nums[i] , nums[i+1] = nums[i+1] , nums[i]
                swapped = True
            print(c,j,i,nums)
        if not swapped:
            break
        return nums

nums=[7,5,3,6,1]
print(BubbleSort(nums))


'''def BubbleSort(nums):
    c+=1
    if nums[i] > nums[i+1]:
        nums[i] , nums[i+1] = nums[i+1] , nums[i]
    print(c,i)
    return nums
nums=list(range(100))
print(nums)'''