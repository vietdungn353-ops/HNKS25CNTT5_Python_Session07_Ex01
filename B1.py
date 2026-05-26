# Chương trình gặp lỗi ko đúng địng dạng do tính Bất Biến(immutable) 
# của chuỗi kí tự trong python, sau khi dùng cái method lên chuỗi ban 
# đầu sẽ không làm thay đổi chuỗi mà chúng ta cần ra 1 vùng nhớ ghi  
# nhớ sự thay đổi của chuỗi đó nên cách giải quyết:
#   - Cách 1: tạo ra các biến lưu trữ chuỗi sau khi đã thay đổi
#   - Cách 2: in trực tiếp những thay đổi của biến đó

student_name = "  nguYEn vAn a "
student_code = " rk-001-python  "
email = " Student01@GMAIL.COM  "

print("Ho tên:", student_name.strip().title())
print("Mã học vien:", student_code.strip().upper())
print("Email:", email.strip().lower())