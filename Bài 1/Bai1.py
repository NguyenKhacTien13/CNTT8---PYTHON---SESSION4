print("===== CHƯƠNG TRÌNH TÍNH HÓA ĐƠN RIKKEI STORE =====")

tong_tien = int(input("Nhập tổng số tiền hóa đơn (VND): "))

if tong_tien >= 500000:
    giam_gia = tong_tien * 10 / 100
else:
    giam_gia = 0

so_tien_phai_tra = tong_tien - giam_gia

print("\n===== KẾT QUẢ =====")
print("Tổng tiền ban đầu:", tong_tien, "VND")
print("Số tiền giảm giá:", int(giam_gia), "VND")
print("Số tiền khách phải trả:", int(so_tien_phai_tra), "VND")