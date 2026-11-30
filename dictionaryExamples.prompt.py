student_dict = {
    "roll_no" : 12,
    "name" : "ram",
     "std" : 9,
     "marks" : 90
}

print(student_dict)

roll = student_dict["roll_no"]
print("Roll no  = ",roll)

roll_get = student_dict.get("roll_no")
print("by using get function roll no = ",roll_get)

student_dict ["school"] = "saraswati"
print(student_dict)

#getting all keys
allvalues = student_dict.values()
print(allvalues)

for student_key in student_dict.keys():
    print(student_key)

    for student_value in student_key
