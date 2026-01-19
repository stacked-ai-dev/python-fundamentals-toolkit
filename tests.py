from toolkit import count_vowels, is_even, count_words, find_largest


def test_is_even():
    assert is_even(0) is True
    assert is_even(2) is True
    assert is_even(3) is False
    assert is_even(-4) is True


def test_count_vowels():
    assert count_vowels("hello") == 2
    assert count_vowels("HELLO") == 2
    assert count_vowels("xyz") == 0
    assert count_vowels("") == 0
    assert count_vowels("A quick brown fox") == 5

def test_count_words():
    assert count_words("hello world") == 2
    assert count_words("   hello   world   ") == 2
    assert count_words("") == 0
    assert count_words("one") == 1
    assert count_words("one two three") == 3

def test_find_largest():
    assert find_largest([1, 2, 3]) == 3
    assert find_largest([-10, -5, -20]) == -5
    assert find_largest([5]) == 5



def run_all_tests():
    test_is_even()
    test_count_vowels()
    test_count_words()
    test_find_largest()
    print("All tests passed.")

if __name__ == "__main__":
    run_all_tests()
