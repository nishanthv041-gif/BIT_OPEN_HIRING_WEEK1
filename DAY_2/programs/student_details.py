"""Display a student's details entered by the user."""


def main():
    name = input("Enter student name: ").strip()
    age_text = input("Enter age: ").strip()
    course = input("Enter course: ").strip()

    if not name or not course:
        print("Name and course cannot be empty.")
        return

    try:
        age = int(age_text)
        if age <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid positive whole-number age.")
        return

    print("\nStudent Details")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Course: {course}")


if __name__ == "__main__":
    main()

# Sample input: Priya / 20 / Python
# Sample output: Name: Priya | Age: 20 | Course: Python
