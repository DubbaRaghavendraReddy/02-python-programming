def get_first(items):
    return items[0]

def find_value(items, target):
    for item in items:
        if item == target:
            return True
    return False

nums = [4, 8, 15, 16, 23, 42]
print(get_first(nums))
print(find_value(nums, 23))
print(find_value(nums, 99))   