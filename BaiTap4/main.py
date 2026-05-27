secret_number = 60;
flag = True
for i in range(1,6):
    guess = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))
    if guess == secret_number :
        print("Chúc mừng! bạn đã đoán trúng số bỉ ẩn của trò chơi.")
        flag = False
        break
    elif guess > secret_number :
        print("Gợi ý : số  của bạn lớn hơn mã số may mắn.")
    else:
        print("Gợi ý: số của bạn nhỏ hơn mã số may mắn.")

if (flag == True):
    print("Bạn đã đoán hết lượt")
else:
    print("Bạn sẽ trúng phần quà bí ẩn của chương trình")
