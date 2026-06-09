# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # 1. Tạo bản sao độc lập của danh sách để tránh ảnh hưởng đến danh sách gốc
    # Sử dụng slicing [:] hoặc .copy() hoặc list()
    new_prescription = old_prescription[:] 
    
    # 2. Cập nhật tên thuốc ở vị trí đầu tiên (index 0)
    # Phải gán lại giá trị trả về từ .replace() vào vị trí index đó
    new_prescription = new_prescription.replace("Panadol", "Paracetamol")
    
    # 3. Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)

# In kết quả ra Console
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)