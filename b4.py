age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))

if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")

else:

    if age < 75:
        if 90 <= blood_pressure <= 140:
            if blood_sugar < 150:
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
            else:
                print("TỪ CHỐI PHẪU THUẬT")
        else:
            print("TỪ CHỐI PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
