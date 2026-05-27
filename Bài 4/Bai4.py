print("===== GAME ĐOÁN SỐ MAY MẮN =====")

ma_so_bi_an = 79
doan_dung = False

for luot in range(1, 6):
    du_doan = int(input(f"Lượt {luot} - Nhập số dự đoán: "))

    if du_doan == ma_so_bi_an:
        print("Chúc mừng! Bạn đã đoán đúng và nhận được quà đặc biệt!")
        doan_dung = True
        break
    elif du_doan < ma_so_bi_an:
        print("Số bạn đoán nhỏ hơn mã số bí ẩn.")
    else:
        print("Số bạn đoán lớn hơn mã số bí ẩn.")

if doan_dung == False:
    print("\nBạn đã hết 5 lượt đoán.")
    print("Chúc bạn may mắn lần sau!")