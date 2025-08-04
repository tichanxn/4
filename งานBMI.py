# รับค่าน้ำหนักและส่วนสูง
weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))

# คำนวณค่า BMI
bmi = weight / (height ** 2)

# แสดงค่าผลลัพธ์ BMI
print(f"BMI = {bmi:.1f}")

# แสดงเกณฑ์วิเคราะห์สุขภาพ
if bmi < 18.5:
    print("Underweight")
elif 18.5 <= bmi <= 24.9:
    print("Normal weight")
elif 25 <= bmi <= 29.9:
    print("Overweight")
else:
    print("Obesity")
