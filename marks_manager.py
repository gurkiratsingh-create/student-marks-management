import json

FILE = "data.json"


def load_data():
    try:
        with open(FILE, "r") as f:
            data = json.load(f)
            return (
                data.get("marks", {}),
                data.get("total", 0),
                data.get("count", 0)
            )
    except (FileNotFoundError, json.JSONDecodeError):
        return {}, 0, 0



def save_data(marks, total, count):
    with open(FILE, "w") as f:
        json.dump(
            {
                "marks": marks,
                "total": total,
                "count": count
            },
            f,
            indent=4
        )


def add_students(marks, total, count):
    more = int(input("How many students to add? "))

    for _ in range(more):
        name = input("Enter student name: ")
        mark = int(input("Enter marks: "))
        marks[name] = mark
        total += mark
        count += 1

    save_data(marks, total, count)
    print("Students added successfully.")
    return marks, total, count


def display(marks):
    if not marks:
        print("No student records found.")
        return

    for name, mark in marks.items():
        print(f"{name} : {mark}")


def minimum_marks(marks):
    print("Minimum Marks =", min(marks.values()))


def maximum_marks(marks):
    print("Maximum Marks =", max(marks.values()))


def average_marks(total, count):
    avg = total / count
    print("Average Marks =", avg)
    return avg


def above_average(marks, avg):
    students = [name for name, mark in marks.items() if mark > avg]
    print("Students above average:", students)
