from marks_manager import *

marks, total, count = load_data()
avg = 0

while True:
    print("\n----- Student Marks Management -----")
    print("1. Add Students")
    print("2. Display Records")
    print("3. Minimum Marks")
    print("4. Maximum Marks")
    print("5. Average Marks")
    print("6. Students Above Average")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        marks, total, count = add_students(marks, total, count)

    elif choice == "2":
        display(marks)

    elif choice == "3":
        if marks:
            minimum_marks(marks)
        else:
            print("No data available.")

    elif choice == "4":
        if marks:
            maximum_marks(marks)
        else:
            print("No data available.")

    elif choice == "5":
        if count > 0:
            avg = average_marks(total, count)
        else:
            print("No students added yet.")

    elif choice == "6":
        if count > 0:
            above_average(marks, avg)
        else:
            print("Calculate average first.")

    elif choice == "7":
        print("Exiting program...")
        break

    else:
        print("Invalid choice.")
