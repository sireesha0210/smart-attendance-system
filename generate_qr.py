import qrcode
import pandas as pd

# Student data (you can load from Excel or database too)
students = [
    {"id": "S001", "name": "Alice"},
    {"id": "S002", "name": "Bob"},
    {"id": "S003", "name": "Charlie"},
]

# Save student details for reference
pd.DataFrame(students).to_csv("students.csv", index=False)

# Generate QR for each student
for student in students:
    data = f"{student['id']},{student['name']}"
    img = qrcode.make(data)
    img.save(f"{student['id']}.png")
    print(f"QR generated for {student['name']}")
