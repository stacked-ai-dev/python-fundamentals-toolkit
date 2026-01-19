"""
python-fundamentals-toolkit

A collection of foundational interview functions.
Standard library only.
"""

"""Is Even"""
def is_even(n: int) -> bool:
    """
    Return True if n is even, otherwise False.

    Rules:
    - n must be an int (bool is not allowed).
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an int (bool is not allowed)")

    return n % 2 == 0



"""Count Vowels"""

def count_vowels(text: str) -> int:
    """
    Count the number of vowels in a string.
    Vowels: a, e, i, o, u (case-insensitive).
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    vowels = "aeiou"
    count = 0

    for char in text.lower():
        if char in vowels:
            count += 1

    return count


"""Count Words"""

def count_words(text: str) -> int:
    """
    Count the number of words in a string.
    Words are separated by whitespace.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    
    text = text.strip()
    if not text:
        return 0
    
    words = text.split()
    return len(words)


"""Find largest"""

def find_largest(nums: list[int]) -> int:

    """
    Find the largest number in a list of integers.
    """

    if not isinstance(nums, list):
        raise TypeError("nums must be a list")
    
    if len(nums) == 0:
        raise ValueError("nums must not be empty")
    
    largest = None

    for num in nums:
        if isinstance(num, bool) or not isinstance(num, int):
            raise TypeError("all items in nums must be ints (bool not allowed)")

        if largest is None or num > largest:
            largest = num
    return largest