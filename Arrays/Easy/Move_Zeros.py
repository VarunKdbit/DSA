# Given an integer array nums, move all zeroes to the end while maintaining the relative order of the non-zero elements.
# LeetCode 283

def Mov(nums) :
    j=0
    for i in range (0,len(nums)) :
        if nums[i] != 0 :
            nums[j],nums[i]=nums[i],nums[j]
            j+=1
    return nums 

nums=[0, 4, 0, 7, 0, 2]
print(Mov(nums))

