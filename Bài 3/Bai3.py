print("===== CHƯƠNG TRÌNH TÌM HÓA ĐƠN MAX - MIN =====")

so_luong_hoa_don = int(input("Nhập số lượng hóa đơn trong ca: "))

hoa_don_max = 0
hoa_don_min = 0

for i in range(1, so_luong_hoa_don + 1):
    gia_tri = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if i == 1:
        hoa_don_max = gia_tri
        hoa_don_min = gia_tri
    else:
        if gia_tri > hoa_don_max:
            hoa_don_max = gia_tri

        if gia_tri < hoa_don_min:
            hoa_don_min = gia_tri

print("\n===== KẾT QUẢ =====")
print("Hóa đơn lớn nhất:", hoa_don_max, "VND")
print("Hóa đơn nhỏ nhất:", hoa_don_min, "VND")