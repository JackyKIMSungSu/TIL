# Comprehension
# - 

# before comprehension
nums = [1,2,3,4,5]
result = []

for num in nums:
    result.append(num*2)
print(result)

# using comprehension

result = [num * 2 for num in nums]
