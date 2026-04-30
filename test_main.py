from main import reverse_string, is_palindrome


def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("abc") == "cba"


def test_is_palindrome():
    assert is_palindrome("madam") is True
    assert is_palindrome("nurses run") is True
    assert is_palindrome("hello") is False

