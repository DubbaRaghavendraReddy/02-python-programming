def is_palindrome(word: str) -> bool:
    return word == word[::-1]


test_words = ["madam", "hello", "a"]

for w in test_words:
    print(f"{w}: {is_palindrome(w)}")