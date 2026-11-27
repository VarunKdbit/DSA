#find the largest number in an array 

nums=[3,5,7,2,1,9,0]
largest=nums[0]
for i in range (1, len(nums)) :
    if nums[i]>largest :
        largest=nums[i]
print(largest)

# Time Complexity : O(n)
# Space Complexity : O(1)