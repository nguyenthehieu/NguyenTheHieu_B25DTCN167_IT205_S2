ten = input("Nhập tên bệnh nhân: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
chi_phi = float(input("Nhập chi phí khám: "))
nam_hien_tai = 2026

if ten.strip() == "":
 print("Tên không được để trống!")

elif nam_sinh < 1900 or nam_sinh > nam_hien_tai:
    print("Năm sinh không hợp lệ!")

elif so_ngay_benh < 0:
    print(" Số ngày bị bệnh không hợp lệ!")

elif nhiet_do < 30 or nhiet_do > 45:
    print("Nhiệt độ không hợp lệ!")

elif chi_phi <= 0:
    print("Chi phí khám phải > 0!")

else:
    tuoi = nam_hien_tai - nam_sinh
    phu_phi = chi_phi * 0.1
    tong_chi_phi = chi_phi + phu_phi

    if nhiet_do > 38 and so_ngay_benh > 3:
        tinh_trang = "Nguy hiểm"
    elif nhiet_do > 38:
        tinh_trang = "Sốt cao"
    elif nhiet_do > 37.5:
        tinh_trang = "Sốt nhẹ"
    else:
        tinh_trang = "Bình thường"

    if tinh_trang == "Nguy hiểm":
        if tuoi > 60:
            uu_tien = "Cấp cứu"
        else:
            uu_tien = "Ưu tiên cao"
    else:
        uu_tien = "Bình thường"

    muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

    print("\n--- KẾT QUẢ ---")
    print("Tên:", ten)
    print("Tuổi:", tuoi)
    print("Nhiệt độ:", nhiet_do, "°C")
    print("Số ngày bệnh:", so_ngay_benh)
    print("\nTình trạng:", tinh_trang)
    print("Mức độ ưu tiên:", uu_tien)
    print("\nTổng chi phí:", tong_chi_phi, "VND")
    print("Mức chi phí:", muc_chi_phi)