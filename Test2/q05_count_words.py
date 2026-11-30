def count_words(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    for text, expected in [
        ("The cat and the hat", {"the": 2, "cat": 1, "and": 1, "hat": 1}),
        ("", {}),
    ]:
        result = count_words(text)
        assert result == expected
        print(result)


# Example output
# {'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
# {}
