import re


def find_ips(text):
    pattern = r"(?<![0-9])(?<![0-9]\.)[0-9]{1,3}(?:\.[0-9]{1,3}){3}(?![0-9]|\.[0-9])"
    return re.findall(pattern, text)


if __name__ == "__main__":
    for text, expected in [
        (
            "Blocked 203.0.113.45 and 10.0.0.5, allowed 192.168.1.10.",
            ["203.0.113.45", "10.0.0.5", "192.168.1.10"],
        ),
        ("no addresses here", []),
    ]:
        result = find_ips(text)
        assert result == expected
        print(result)


# Example output
# ['203.0.113.45', '10.0.0.5', '192.168.1.10']
# []
