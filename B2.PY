# lỗi logic: chương trình đang sử dụng sai toán tử logic or 

print("--- BLOOD DONOR SCREENING SYSTEM ---")

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE.")

    if donor_age < 18 and donor_weight < 50:
        print("Underage and underweight.")

    elif donor_age < 18:
        print("Donor is under 18 years old.")

    elif donor_weight < 50:
        print("Donor weight is below 50kg.")