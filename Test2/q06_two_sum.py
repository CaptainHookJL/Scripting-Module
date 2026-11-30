def two_sum(nums, target):
    seen = {}
    for index, number in enumerate(nums):
        complement = target - number
        if complement in seen:
            return [seen[complement], index]
        seen[number] = index
    raise ValueError("No pair adds up to the target")


if __name__ == "__main__":
    for nums, target, expected in [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
    ]:
        result = two_sum(nums, target)
        assert sorted(result) == expected
        print(result)


# Example output
# [0, 1]
# [1, 2]
# [0, 1]
