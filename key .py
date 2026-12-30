student = {
    "name": "Anu",
    "age": 20,
    "mark": 90
}

key = input("Enter key to remove: ")

if key in student:
    del student[key]
    print("Updated dictionary:", student)
else:
    print("Key not found")