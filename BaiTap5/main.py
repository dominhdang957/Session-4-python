count = 1
total = 0
count_order = 0
count_big_bill = 0
while True:
    customer_price = int(input(f"Khách hàng {count} Nhập giá trị cho hóa đơn : "))
    total = total + customer_price
    choice = input("Có muốn nhập tiếp không? (C/K): ")
    count_order = count
    count = count +  1

    if choice.lower() == "k":
        break;
    if (customer_price >= 1000000):
        count_big_bill += 1

print("=" * 60)
print("BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE")
print("=" * 60)
print("Tổng hóa đơn đã xử lý: ",count_order)
print("Tổng doanh thu ngày hôm nay: ",total)
print("Số hóa đơn lớn hơn 10000000: ",count_big_bill)
print(f"Tỉ lệ hóa đơn lớn đạt {(count_big_bill / count_order)* 100 } %")