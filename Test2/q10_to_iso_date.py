import re


def to_iso_date(text):
    match = re.fullmatch(r"([0-9]{2})/([0-9]{2})/([0-9]{4})", text)
    if match is None:
        return None
    day, month, year = match.groups()
    return f"{year}-{month}-{day}"


if __name__ == "__main__":
    for text, expected in [
        ("03/11/2026", "2026-11-03"),
        ("2026-11-02", None),
        ("3/11/2026", None),
    ]:
        result = to_iso_date(text)
        assert result == expected
        print(result)


# Example output
# 2026-11-03
# None
# None
