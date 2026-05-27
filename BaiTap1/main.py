total_bill = 0
discount = 0
while True :
    print("=" * 60)
    print("HỆ THỐNG THU NGÂN REKEI EDUCATION")
    print("=" * 60)
    print("1.Nhập số tiền của hóa đơn.")
    print("2.Áp dụng chương trình khuyến mãi cho hóa đơn.")
    print("3.Tính số tiền thực tế khách hàng phải trả.")
    choice = int(input("Nhập vào lựa chọn của bạn: "))
    match choice:
        case 1 :
            total_bill = float(input("Nhập vào tổng số tiền của hóa đơn :"))
        case 2 :
            if total_bill == 0: 
                print("Bạn phải nhập vào tổng số tiền quá đơn")
            elif total_bill >= 500000 :
                discount = total_bill * 0.1
                print("Quý khách được  giảm 10% trên tổng số tièn")
            else :
                discount = 0
                print("Quý khách không được giảm giá")
        case 3 :
            final_amount = total_bill - discount
            print("Số tiền ban đầu : ", total_bill ,"VND")
            print("Số tiền được giảm giá : ", discount ,"VND")
            print("tổng số tiền khách phải trả ",final_amount,"VND")
            break
        case _:
            print("Không có chức năng này")
            