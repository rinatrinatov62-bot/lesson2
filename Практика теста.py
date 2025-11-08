'''**args** просто занчение'''
'''**kwargs** не просто значение а с именем (ключом)'''
 
def print_numbers(nums):
    for i in range(len(nums)):
        if i != len(nums) - 1:
            print(nums[i], end=', ')
        else:
            print(nums[i], end='')

def create_profile(*hobbies, **info, ):
    for key in kwargs:
        print(key, kwargs[key])
    for hobby in args:
        print(hobby)
