data=open('data/data01.txt','r')
nums=data.read().split(',')
for i in range(len(nums)):
    nums[i] = int(nums[i])
print(nums)