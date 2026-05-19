print (" --- HỆ THỐNG GỪI EMAIL THƯỜNG TẾT -- ")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" -- Đang xử lý nhân vien số", employee_number, " -- ")

# Yêu cầu kế toán nhập dữ liệu
    working_days = int(input ("Nhập số ngày công trong thang: "))

# Kiểm tra iều kiện
    if working_days == 0:
        print ("CANH BAO: Nhân viên nghi ca thang. Không xet duyet thưong.")
        continue

    bonus_amount = working_days * 200000
    print("-> Đã gui Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiền thưởng!")


print ("Đã hoàn tat qua trình duyệt thường cho 3 nhân viên!")

