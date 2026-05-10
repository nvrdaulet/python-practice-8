import csv


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")

        try:
            with open(self.filename, encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    self.students.append(row)

            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students

        except FileNotFoundError:
            print(f"Error: {self.filename} not found.")
            return []

    def preview(self, n=5):
        print()
        print(f"First {n} rows:")
        print("-" * 30)

        for i in range(n):
            print(
                f"{self.students[i]['student_id']} | "
                f"{self.students[i]['age']} | "
                f"{self.students[i]['gender']} | "
                f"{self.students[i]['country']} | "
                f"GPA: {self.students[i]['GPA']}"
            )

        print("-" * 30)
