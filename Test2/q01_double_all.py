def double_all(numbers):
    return [number * 2 for number in numbers]


if __name__ == "__main__":
    for numbers, expected in [
        ([1, 2, 3], [2, 4, 6]),
        ([-5, 0, 10], [-10, 0, 20]),
        ([], []),
    ]:
        original = numbers.copy()
        result = double_all(numbers)
        assert result == expected
        assert numbers == original and result is not numbers
        print(result)


# Example output
# [2, 4, 6]
# [-10, 0, 20]
# []
