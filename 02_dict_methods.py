marks = {
    "Adnan": 100,
    "Shubham": 56,
    "Rohan": 23,
    0: "Adnan"
}

# print(marks.items())
# print(marks.keys())
# print(marks.values())
# marks.update({"Adnan": 99, "Rohan": 100})
# print(marks)

print(marks.get("Adnan2")) # Prints None
print(marks["Adnan2"]) # Returns an error