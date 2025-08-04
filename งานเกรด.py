# รับค่าคะแนนเต็มจำนวนเต็ม
score = int(input("กรุณาใส่คะแนนเต็ม: "))

# กำหนดเกรดตามช่วงคะแนน
if score >= 80:
    grade = "A"
elif 70 <= score <= 79:
    grade = "B"
elif 60 <= score <= 69:
    grade = "C"
elif 50 <= score <= 59:
    grade = "D"
else:
    grade = "F"

# แสดงผลเกรด
print(f"เกรดที่ได้คือ: {grade}")
