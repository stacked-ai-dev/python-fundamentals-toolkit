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

"""Sum Even Numbers"""

def sum_even_in_range(start: int, end: int) -> int:
    """
    Return the sum of all even numbers between start and end (inclusive).
    
    Rules:
    - start and end must be integers (bool not allowed).
    -start can be greater than end (swap internally).
    """
    if isinstance(start, bool) or not isinstance(start, int):
        raise TypeError("start must be an int (bool is not allowed)")
    if isinstance(end, bool) or not isinstance(end, int):
        raise TypeError("end must be an int (bool is not allowed)")
    
    if start > end:
        start, end = end, start

    total = 0
    for n in range(start, end + 1):
        if n % 2 ==0:
            total += n
    return total


"""Word Frequency"""

import string

def word_frequency(text: str) -> dict[str, int]:
    """
    Return a frequency dictionary of words in the given text.
    
    Normalisation:
    - case-insensitive
    - strips basic punctuation

    Example:
    "Hi, hi!" -> {"hi": 2}
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    
    #lowercase and replace punctuation with spaces
    cleaned_chars = []
    for ch in text.lower():
        if ch in string.punctuation:
            cleaned_chars.append(" ")
        else:
            cleaned_chars.append(ch)

    cleaned = "".join(cleaned_chars)
    words = cleaned.split()

    freq: dict[str, int] = {}
    for w in words:
        if w in freq:
            freq[w] += 1
        else:
            freq[w] = 1
    return freq


"""Simple Calculator"""

def simple_calculator(a: int | float, b: int | float, op: str) -> float:
    """
    Perform a simple calculation on two numbers.

    Supported operators:
    + addition
    - substraction
    * multiplication
    / division

    Rules:
    - a and b must be numbers (int or float, bool not allowed)
    - op must be one of: "+", "-", "*", "/"
    - division by zero is not allowed
    """
    if isinstance (a, bool) or not isinstance(a, (int, float)):
        raise TypeError("a must be a number (int or float, bool not allowed)")
    if isinstance (b, bool) or not isinstance(b, (int, float)):
        raise TypeError("b must be a number (int or float, bool not allowed)")
    if not isinstance(op, str):
        raise TypeError("op must be a string")
    
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ValueError("division by zero is not allowed")
        return a / b
    else:
        raise ValueError('op must be one of: "+", "-", "*", "/"')