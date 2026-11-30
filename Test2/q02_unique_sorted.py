def unique_sorted(items):
    return sorted(set(items))


if __name__ == "__main__":
    for items, expected in [
        ([3, 1, 3, 2, 1], [1, 2, 3]),
        (["b", "a", "b"], ["a", "b"]),
        ([], []),
    ]:
        result = unique_sorted(items)
        assert result == expected
        print(result)


# Example output
# [1, 2, 3]
# ['a', 'b']
# []
