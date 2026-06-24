# set
music_club = {"ruckchart", "somying", "somchai", "arnon"}
color = {"red", "green", "blue", "yellow","orange"} 
fruits = {"apple", "banana", "orange", "grape"}
#print(music_club)
#print(f"รายชื่อ: {music_club}")
#print(f"สี: {color}")
#print(f"ผลไม้: {fruits}")

# Union (|)
all_member = music_club | color | fruits
print(f"สมาชิกทั้งหมด: {all_member}")

# intersection (&)
color_fruits = color & fruits
print(f"ที่เหมือนกัน: {color_fruits}")

# Difference (-)
def_color_fruits = color - fruits
print(f"สีที่ไม่ใช่ผลไม้: {def_color_fruits}")

# Symmetric Difference (^)
sym_color_fruits = color ^ fruits
print(f"สีที่ไม่เหมือนผลไม้: {sym_color_fruits}")

# การตรวจสอบสมาชิกอยู่ใน Set หรือไม่
set_check = {"orange", "banana"}
if set_check.issubset(music_club):
    print("มี")
else:
    print("ไม่มี")