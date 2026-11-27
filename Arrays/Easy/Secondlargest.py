#find second largest distinct element
nums = [10,10,5,5]
largest=float('-inf')
second=float('-inf')
for i in range (1,len(nums)) :
    if nums[i]>largest :
        second=largest
        largest=nums[i]
    elif second<nums[i]<largest :
        second=nums[i]
print("largest",largest)
print("second largest ",second)

# Time Complexity : O(n)
# Space Complexity : O(1)