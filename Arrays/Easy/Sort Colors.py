def sc(nums) :
    j=0
    for i in range (1,len(nums)) :
        if nums[i] < nums[j] :
            nums[j],nums[i]=nums[i],nums[j]
            j+=1
            
    return nums

nums = [2,0,2,1,1,0]
print(sc(nums))

