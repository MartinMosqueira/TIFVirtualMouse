from pathlib import Path
import csv
from collections import Counter


class ToolsCSV:
    def __init__(self, path_csv):
        self.path_csv = Path(path_csv)

    def quantity_by_class(self):
        """
        Count the number of rows per class in the CSV file.
        """
        column_name = "label"
        counter = Counter()

        try:
            with self.path_csv.open("r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    counter[row[column_name]] += 1
        except (FileNotFoundError, PermissionError, OSError) as exc:
            print(f"Error opening file {self.path_csv}: {exc}")
            return

        for classes, total in counter.most_common():
            print(f"{classes}: {total}")

    def write_csv(self, path_file):
        """
        write the contents of one CSV file to another
        :param path_file: path to the copy CSV file
        """
        try:
            with open(path_file, "r", encoding="utf-8", newline="") as copy_file:
                reader = csv.reader(copy_file)
                with open(self.path_csv, "a", encoding="utf-8", newline="") as write_file:
                    writer = csv.writer(write_file)
                    for row in reader:
                        writer.writerow(row)
        except (FileNotFoundError, PermissionError, OSError) as exc:
            print(f"Error writing to file {self.path_csv}: {exc}")
            return

        print(f"CSV file written to {self.path_csv}")


if __name__ == "__main__":
    tools_csv = ToolsCSV("../training/")
