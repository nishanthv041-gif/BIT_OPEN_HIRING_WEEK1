"""Get student details using input() and display them."""


def read_positive_age(prompt):
    """Read a positive whole-number age from the user."""
    while True:
        try:
            age = int(input(prompt))
            if age > 0:
                return age
            print("Age must be positive.")
        except ValueError:
            print("Please enter a valid whole-number age.")


name = input("Enter student name: ").strip()
age = read_positive_age("Enter student age: ")
course = input("Enter course name: ").strip()

if not name or not course:
    print("Name and course cannot be empty.")
else:
    print("\nStudent Details")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Course: {course}")
