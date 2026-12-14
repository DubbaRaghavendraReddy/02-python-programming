
# Day 02 - Python Arrays (Lists)

# 1. Create a list
nums = [4, 8, 15, 16, 23, 42]

# 2. Print every item using a loop
print("List items:")

for num in nums:
    print(num)


# 3. Find the biggest number without max()
def find_max(items):
    biggest = items[0]

    for item in items:
        if item > biggest:
            biggest = item

    return biggest


# 4. Test cases
print("Test 1:", find_max([4, 8, 15, 16, 23, 42]))
print("Test 2:", find_max([-5, -2, -9]))
