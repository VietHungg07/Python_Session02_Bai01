# qua code đề bài cho nhịp tim lần lượt được sắp xếp theo điều kiện heart >  100 -> heart > 120 -> heart < 60 -> 100 > heart > 60
# từ đó khi heart > 100 được đặt ngoài cùng thì nhập 135 vẫn sẽ ăn vào điều kiện > 100 (ở ngoài cùng) nên sẽ không ăn vào điều kiện > 120 ở trong

# sửa code
print(" --- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")