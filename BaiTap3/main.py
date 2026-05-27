total_bill = []
quantity_bill = 0
while True :
    print("=" * 60)
    print("HỆ THỐNG KIỂM TOÁN REKEI EDUCATION")
    print("=" * 60)
    print("1.Nhập số lượng của hóa đơn.")
    print("2.Nhập giá trị cho từng hóa đơn.")
    print("3.Tìm .")
    choice = int(input("Nhập vào lựa chọn của bạn: "))
    match choice:
        case 1 :
            quantity_bill = int(input("Nhập vào tổng số lượng hóa đơn đã xuất trong ca: "))
        case 2 :
            if quantity_bill == 0:
                print("Vui lòng nhập vào số lượng hóa đơn .")
            else : 
               total_bill.clear()
               for i in range(1,quantity_bill + 1):
                 price_bill = float(input(f"Nhập giá trị hóa đơn thứ {i} : "))
                 total_bill.append(price_bill)
        case 3: 
            if len(total_bill) == 0:
                print("Bạn chưa nhập số tiền của hóa đơn")
            else:
                print("=" * 60)
                print("HỆ THỐNG KIỂM TOÁN CA RIKKEI STORE")
                print("=" * 60)
                print("Hóa đơn có giá trị thấp nhất: ", min(total_bill))
                print("Hóa đơn có giá trị cao nhất: ",max(total_bill))
                break
        case _:
            print("Hệ thống không có chức năng này")


                 
    