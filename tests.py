from toolkit import count_vowels, is_even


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

def run_all_tests():
    test_is_even()
    test_count_vowels()
    print("All tests passed.")

if __name__ == "__main__":
    run_all_tests()
