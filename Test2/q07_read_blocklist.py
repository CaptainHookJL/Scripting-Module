import argparse


def read_blocklist(path):
    addresses = set()
    with open(path, encoding="utf-8") as file:
        for line in file:
            address = line.strip()
            if address and not address.startswith("#"):
                addresses.add(address)
    return addresses


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Read the supplied blocklist fixture.")
    parser.add_argument("path", nargs="?", default="blocklist.txt")
    args = parser.parse_args()

    result = read_blocklist(args.path)
    assert result == {"203.0.113.45", "198.51.100.7", "185.220.101.4", "192.0.2.99"}
    print(result)


# Example output
# {'185.220.101.4', '192.0.2.99', '203.0.113.45', '198.51.100.7'}
