# Danh sách thuốc ngày hôm qua
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    # 1. Dùng slice để copy độc lập danh sách (vấn đề Aliasing đã được giải quyết)
    new_prescription = old_prescription[:]
    
    # 2. Truy cập vào phần tử tại vị trí [0] (là một chuỗi), 
    # thực hiện replace và gán lại kết quả vào chính vị trí đó trong list.
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    # 3. Thêm thuốc mới vào danh sách đã copy
    new_prescription.append("Oresol")
    
    return new_prescription
    
# Kết quả thực thi
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)