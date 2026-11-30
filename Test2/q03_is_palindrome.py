def is_palindrome(text):
    normalized = text.lower().replace(" ", "")
    return normalized == normalized[::-1]


if __name__ == "__main__":
    for text, expected in [
        ("Level", True),
        ("Never odd or even", True),
        ("python", False),
        ("", True),
    ]:
        result = is_palindrome(text)
        assert result is expected
        print(result)


# Example output
# True
# True
# False
# True
