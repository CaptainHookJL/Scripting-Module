def invert_dict(d):
    return {value: key for key, value in d.items()}


if __name__ == "__main__":
    for mapping, expected in [
        ({"a": 1, "b": 2}, {1: "a", 2: "b"}),
        ({"admin": "S001", "guest": "S002"}, {"S001": "admin", "S002": "guest"}),
        ({}, {}),
    ]:
        result = invert_dict(mapping)
        assert result == expected
        print(result)


# Example output
# {1: 'a', 2: 'b'}
# {'S001': 'admin', 'S002': 'guest'}
# {}
