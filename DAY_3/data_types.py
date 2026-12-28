"""Demonstrate common built-in Python data types."""

# int stores a whole number.
student_age = 20
# float stores a number with a decimal part.
attendance = 92.5
# str stores text.
student_name = "Priya"
# bool stores True or False.
is_enrolled = True
# list is ordered and changeable.
subjects = ["Python", "Math", "English"]
# tuple is ordered and cannot be changed after creation.
course_codes = ("PY101", "MA101")
# set stores unique values and has no guaranteed order.
skill_set = {"Python", "Git", "Python"}
# dict stores data as key-value pairs.
student = {"name": "Priya", "age": 20, "course": "Python"}

for label, value in (
    ("student_age", student_age),
    ("attendance", attendance),
    ("student_name", student_name),
    ("is_enrolled", is_enrolled),
    ("subjects", subjects),
    ("course_codes", course_codes),
    ("skill_set", skill_set),
    ("student", student),
):
    print(f"{label}: {value} ({type(value).__name__})")
