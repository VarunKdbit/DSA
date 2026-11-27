def Run_sum(arr) :
    for i in range (1,len(arr)) :
        arr[i]+=arr[i-1]
    return arr
nums=[10, -10, 20, -20]
print(Run_sum(nums))