word = input("Enter a word: ")

# Method 1: slicing
sliced_reverse = word[::-1]

# Method 2: loop building a new string
loop_reverse = ""
for char in word:
    loop_reverse = char + loop_reverse

print(sliced_reverse)
print(loop_reverse)