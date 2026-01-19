from toolkit import is_even


def test_is_even():
    assert is_even(0) is True
    assert is_even(2) is True
    assert is_even(3) is False
    assert is_even(-4) is True


def run_all_tests():
    test_is_even()
    print("All tests passed.")


if __name__ == "__main__":
    run_all_tests()
