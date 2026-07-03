student = {"name": "Adnan"}

student.setdefault("age", 18)
student.setdefault("name", "Bob")

print(student)
# {'name': 'Adnan', 'age': 18}