from toolkit import count_vowels, is_even, count_words, find_largest, sum_even_in_range, word_frequency, simple_calculator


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

def test_sum_even_in_range():
    assert sum_even_in_range(1, 10) == 30   # 2+4+6+8+10
    assert sum_even_in_range(10, 1) == 30   # order reversed
    assert sum_even_in_range(2, 2) == 2
    assert sum_even_in_range(3, 3) == 0

def test_word_frequency():
    assert word_frequency("") == {}
    assert word_frequency("Hi hi") == {"hi": 2}
    assert word_frequency("Hi, hi!") == {"hi": 2}
    assert word_frequency("a a a b") == {"a": 3, "b": 1}

def test_simple_calculator():
    assert simple_calculator(2, 3, "+") == 5
    assert simple_calculator(5, 2, "-") == 3
    assert simple_calculator(4, 3, "*") == 12
    assert simple_calculator(10, 2, "/") == 5




def run_all_tests():
    test_is_even()
    test_count_vowels()
    test_count_words()
    test_find_largest()
    test_sum_even_in_range()
    test_word_frequency()
    test_simple_calculator()
    print("All tests passed.")

if __name__ == "__main__":
    run_all_tests()
