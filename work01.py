# Dictionary
phone_book = {}
phone_dook = dict()

# สร้างค่าใน Dict
student = {
    "name": "John",
    "gender" : "male",
    "age" : 20,
    "tel" : "0123456789"
}
# ลบค่า
del student["age"]
removed_value = student.pop("age", "ไม่มีข้อมูล")
print(student)
print(removed_value)

#print(student["name"])
#name_student = student.get("name", "No name")
#print(name_student)


# room_number, capacity ,equipment, teacher

#class_room = {
#    "room_number": "r302",
#    "capacity": 30,
#    "equipment": ["computer", "projector", "microphone"],
#    "teacher": {
#        "name": "Somying Ruckchart",
#        "subject": "Python Programming",
#        "tel": "0123456789"
#    }
#}   
#print(class_room["teacher"]["name"])
#name = class_room.get("class_room", "ไม่มีข้อมูล")
