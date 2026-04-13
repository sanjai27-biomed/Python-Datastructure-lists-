nums=[3,7,2,9,5]
minimum=nums[1]
for num in nums:
    if num<minimum:
        minimum=num
print("Minimum numbers:", minimum)