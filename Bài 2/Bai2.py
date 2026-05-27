print("===== CHƯƠNG TRÌNH THỐNG KÊ DOANH THU TUẦN =====")

tong_doanh_thu = 0
so_ngay_dat_muc_tieu = 0

for ngay in range(1, 8):
    doanh_thu = int(input(f"Nhập doanh thu Ngày {ngay} (VND): "))

    tong_doanh_thu += doanh_thu

    if doanh_thu >= 5000000:
        so_ngay_dat_muc_tieu += 1

doanh_thu_trung_binh = tong_doanh_thu / 7

print("\n===== KẾT QUẢ THỐNG KÊ =====")
print("Tổng doanh thu cả tuần:", tong_doanh_thu, "VND")
print("Doanh thu trung bình mỗi ngày:", int(doanh_thu_trung_binh), "VND")
print("Số ngày đạt doanh thu từ 5,000,000 VND trở lên:", so_ngay_dat_muc_tieu)