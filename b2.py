# (1) Phân tích lỗi
# Nguyên nhân lỗi
# Biến total_students được khai báo ngoài vòng lặp chi nhánh nên không được reset về 0 khi chuyển sang chi nhánh mới.
# Vì vậy hệ thống bị cộng dồn dữ liệu của các chi nhánh trước.

# Chi nhánh 1
# Dữ liệu:
# 30, 25, 28
# Tính: 0 + 30 + 25 + 28 = 83
# Kết quả hiển thị: 83 học viên
# Giải thích
# Chi nhánh 1 đúng vì ban đầu total_students = 0.

# Chi nhánh 2
# Dữ liệu: 20, 22, 18
# Sau chi nhánh 1:
# total_students = 83
# Tiếp tục cộng: 83 + 20 + 22 + 18 = 143
# Giải thích
# Kết quả đúng phải là 60 nhưng hệ thống hiển thị 143 vì đã cộng dồn thêm 83 học viên của Chi nhánh 1.

# Chi nhánh 3
# Dữ liệu: 35, 32, 30
# Sau chi nhánh 2:
# total_students = 143
# Tiếp tục cộng: 143 + 35 + 32 + 30 = 240
# Giải thích
# Kết quả đúng phải là 97 nhưng hệ thống hiển thị 240 vì tiếp tục cộng dồn dữ liệu của cả Chi nhánh 1 và 2.

# (2) Sửa lỗi
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):

    total_students = 0

    print(f"\nChi nhánh {branch}")

    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")