print("===== HỆ THỐNG TỔNG KẾT DOANH THU =====")

tong_doanh_thu = 0
tong_hoa_don = 0
hoa_don_lon = 0

while True:
    lua_chon = input("\nNhấn Enter để nhập hóa đơn hoặc nhập K để kết thúc: ")

    if lua_chon == "K" or lua_chon == "k":
        break

    gia_tri = int(input("Nhập giá trị hóa đơn: "))

    tong_doanh_thu += gia_tri
    tong_hoa_don += 1

    if gia_tri >= 1000000:
        hoa_don_lon += 1

if tong_hoa_don > 0:
    ty_le = (hoa_don_lon / tong_hoa_don) * 100
else:
    ty_le = 0

print("\n===== BÁO CÁO TỔNG KẾT =====")
print("Tổng doanh thu:", tong_doanh_thu, "VND")
print("Tổng số hóa đơn:", tong_hoa_don)
print("Tỷ lệ hóa đơn lớn:", round(ty_le, 2), "%")