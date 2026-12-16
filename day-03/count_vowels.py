def count_vowels(text: str) -> int:
    vowels = {"a", "e", "i", "o", "u"}
    count = 0

    for char in text.lower():
        if char in vowels:
            count += 1

    return count


sample = "Hello World"
print(count_vowels(sample))  # 3