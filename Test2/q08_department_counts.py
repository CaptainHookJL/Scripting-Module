import argparse
import csv


def department_counts(path):
    counts = {}
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            department = row["department"]
            counts[department] = counts.get(department, 0) + 1
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Read the supplied staff CSV fixture.")
    parser.add_argument("path", nargs="?", default="staff.csv")
    args = parser.parse_args()

    result = department_counts(args.path)
    assert result == {"IT": 3, "Finance": 2, "HR": 1, "Security": 2}
    print(result)


# Example output
# {'IT': 3, 'Finance': 2, 'HR': 1, 'Security': 2}
