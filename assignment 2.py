import json
import math

TXT_FILE = "records.txt"
JSON_FILE = "records.json"
USER_FILE = "username.json"
FIELDS = ["name", "category", "status", "value", "code"]


def title(text):
    """Print a task heading."""
    print(f"\n===== {text} =====")


# %% Task 1
def read_entire_file():
    """Display the complete contents of the records file."""
    title("Task 1: Online store orders")
    # "with" closes the file automatically, even if an error occurs.
    with open(TXT_FILE, "r", encoding="utf-8") as file:
        content = file.read()
    print(content.rstrip())


# %% Task 2
def read_line_by_line():
    """Display numbered records one line at a time."""
    title("Task 2: Line by line")
    with open(TXT_FILE, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            print(f"{number}. {line.rstrip()}")
    # This is useful for large files because only one line is processed at a time.


# %% Task 3
def parse_records():
    """Read the file and return a list of record dictionaries."""
    with open(TXT_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    # The file is already closed, but the list is still available.
    records = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        record = dict(zip(FIELDS, line.split(";")))
        record["value"] = float(record["value"])
        records.append(record)
    return records


# %% Task 4
def search_records():
    """Display every line that contains the search term, ignoring case."""
    title("Task 4: Search")
    term = input("Enter a name or category: ").strip().lower()
    if not term:
        print("Search term cannot be empty.")
        return

    found = False
    with open(TXT_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if term in line.lower():
                print(line.rstrip())
                found = True
    if not found:
        print("No matching records")


# %% Task 5
def write_summary(records):
    """Write a readable report to summary.txt."""
    title("Task 5: Summary file")
    values = [record["value"] for record in records]
    with open("summary.txt", "w", encoding="utf-8") as file:
        file.write("Topic: Online store orders\n")
        file.write(f"Number of records: {len(records)}\n")
        file.write(f"Total value: {sum(values):.2f} tenge\n")
        file.write(f"Smallest value: {min(values):.2f} tenge\n")
        file.write(f"Largest value: {max(values):.2f} tenge\n")
    with open("summary.txt", "r", encoding="utf-8") as file:
        print(file.read().rstrip())


# %% Task 7
def ask_value():
    """Ask until a non-negative number is entered; return None on q."""
    while True:
        text = input("Value in tenge (q to cancel): ").strip()
        if text.lower() == "q":
            return None
        try:
            value = float(text)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if not math.isfinite(value) or value < 0:
            print("Enter zero or a positive number.")
            continue
        return value


def collect_record():
    """Collect a new record; return None if the user cancels."""
    name = input("Name: ").strip()
    category = input("Category: ").strip()
    status = input("Status: ").strip()
    value = ask_value()
    if value is None:
        return None
    code = input("Code: ").strip()
    return {"name": name, "category": category, "status": status,
            "value": value, "code": code}


# %% Task 6
def append_record():
    """Append one new record to the text file."""
    title("Task 6: Append a record")
    record = collect_record()
    if record is None:
        print("Cancelled. Nothing was added.")
        return

    with open(TXT_FILE, "r", encoding="utf-8") as file:
        content = file.read()

    with open(TXT_FILE, "a", encoding="utf-8") as file:
        # Start on a new line if the file does not end with one.
        if content and not content.endswith("\n"):
            file.write("\n")
        file.write(";".join(str(record[field]) for field in FIELDS) + "\n")

    # Mode "w" would erase all old records and keep only the new one.
    read_entire_file()


# %% Task 8
def calculate_average(total, count):
    """Return the average, or None if count is zero."""
    try:
        average = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return average


# %% Task 9
def show_file_summary(filename):
    """Display nonempty line and word counts for a file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
    else:
        lines = [line for line in content.splitlines() if line.strip()]
        words = content.split()
        print(f"{filename}: {len(lines)} lines, about {len(words)} words")


# %% Tasks 10 and 12
def save_records(records):
    """Save record dictionaries to JSON."""
    # JSON is stored on disk, so data remains after the program stops.
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)


def load_records():
    """Load records from JSON; return an empty list if the file is missing."""
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def calculate_summary(records):
    """Return summary information, or None for an empty list."""
    if not records:
        return None
    values = [record["value"] for record in records]
    total = sum(values)
    return {"count": len(values), "total": total,
            "average": calculate_average(total, len(values)),
            "min": min(values), "max": max(values)}


def display_summary(summary):
    """Display the summary."""
    if summary is None:
        print("No records available")
        return
    print(f"Records: {summary['count']}")
    for key in ["total", "average", "min", "max"]:
        print(f"{key.capitalize()}: {summary[key]:.2f} tenge")


# %% Task 11
def greet_user():
    """Greet a returning user or save the name of a new one."""
    title("Task 11: User")
    try:
        with open(USER_FILE, "r", encoding="utf-8") as file:
            name = json.load(file)
    except FileNotFoundError:
        name = ""
        while not name:
            name = input("Enter your name: ").strip()
        with open(USER_FILE, "w", encoding="utf-8") as file:
            json.dump(name, file, ensure_ascii=False)
        print(f"Nice to meet you, {name}!")
    else:
        print(f"Welcome back, {name}!")


def main():
    """Run all tasks."""
    greet_user()
    read_entire_file()
    read_line_by_line()

    title("Task 3: Data after closing the file")
    records = parse_records()
    print(records)

    search_records()
    write_summary(records)
    append_record()

    title("Task 8: Average")
    print(calculate_average(100, 4))
    print(calculate_average(100, 0))

    title("Task 9: Multiple files")
    for filename in [TXT_FILE, "notes.txt", "missing.txt"]:
        show_file_summary(filename)

    title("Task 10: JSON")
    save_records(parse_records())
    restored = load_records()
    print(restored)
    print(f"Restored records: {len(restored)}")
    print(f"Total value: {sum(r['value'] for r in restored):.2f} tenge")

    title("Task 12: Main program")
    records = load_records()
    record = collect_record()
    if record is not None:
        records.append(record)
        save_records(records)
    display_summary(calculate_summary(records))


if __name__ == "__main__":
    main()