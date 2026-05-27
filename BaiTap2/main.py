total = 0
count = 8
while True:
    print("=" * 60)
    print(" HỆ THỐNG THỐNG KÊ DOANH THU TUẦN RIKKEI STORE ")
    print("=" * 60)
    print("1. Nhập doanh thu 7 ngày trong tuần")
    print("2. Tính toán doanh thu")
    print("3. Thống kê doanh thu")
    print("4. Thoát")

    choice = int(input("Nhập lựa chọn của bạn: "))

    match choice:
        case 1:
            for i in range(1, count):
                revenue = float(input(f"Nhập doanh thu Ngày {i}: "))
                total += revenue
            print("Đã nhập xong doanh thu 7 ngày!")
        case 2:
            if total == 0:
                print("Bạn chưa nhập doanh thu!")
            else:
                average = total / count

                print(f"Tổng doanh thu tuần: {total} VND")
                print(f"Doanh thu trung bình: {average} VND")
        case 3:
            if total == 0:
                print("Bạn chưa nhập doanh thu!")
            else:
                count_price = 0

                for revenue in range(1,count):
                    if revenue >= 5000000:
                        count_price += 1

                print(f"Có {count_price} ngày doanh thu từ 5,000,000 VND trở lên.")

        case 4:
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")