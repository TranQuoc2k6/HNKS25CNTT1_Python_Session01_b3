patient_name = input("Nhập họ và tên bệnh nhân: ")
medical_record = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám chỉ định: ")

print(f"Bệnh nhân: [{patient_name}] - Mã BA: [{medical_record}] - Chuyển tới: [{department}]")

# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
#       + Input gồm: tên bệnh nhân, id bệnh án, khoa khám chỉ định 
#       + Output gồm: tên bệnh nhân, id bệnh án, khoa khám chỉ định  hiển thị trên cùng một dòng

# Các bước cần thực hiện: 
# - B1: tạo các biến patient_name, medical_record, department 
# - B2: dùng input để cho người dùng nhập dữ liệu vào từng biến trên
# - B3: dùng print f string để hiển thị thông tin trên cugnf một dòng