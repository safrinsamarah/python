students = {
    "Safrin": {"grade": 8, "info": (8, "A"), "subjects": {"Math": 85, "English": 90}, "activities": ["Coding", "Music"]},
    "Samarah": {"grade": 9, "info": (9, "B"), "subjects": {"Math": 80, "Science": 88}, "activities": ["Gardening"]},
    "Maliha": {"grade": 7, "info": (7, "A"), "subjects": {"English": 92, "Science": 86}, "activities": ["Makeup"]},
    "Zarif": {"grade": 8, "info": (8, "B"), "subjects": {"Math": 95, "Bangla": 89}, "activities": ["Football"]},
    "Rafi": {"grade": 9, "info": (9, "A"), "subjects": {"Science": 90, "English": 84}, "activities": ["Football"]}
}

# Nested indexing
print(students["Safrin"]["subjects"]["Math"])
print(students["Zarif"]["activities"][0])

# Update and add
students["Maliha"]["subjects"]["Math"] = 95
students["Samarah"]["subjects"]["Science"] = 88
students["Rafi"]["activities"].append("Reading")

# Student Report
for name, data in students.items():
    print("\nStudent:", name)
    print("Grade:", data["grade"])
    print("Class & Section:", data["info"])
    for subject, score in data["subjects"].items():
        print(subject, ":", score)
    for activity in data["activities"]:
        print("Activity:", activity)