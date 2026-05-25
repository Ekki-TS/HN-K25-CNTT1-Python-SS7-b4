number = int(input("Nhập số lượng phiếu đăng ký: "))

if number <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:
    for i in range(1, number + 1):

        print(f"\n===== NHẬP PHIẾU ĐĂNG KÝ {i} =====")
        register = input("Nhập thông tin đăng ký: ").strip()
        parts = register.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = parts[0].title().strip()
        course_name = parts[1].title().strip()
        student_id = parts[2].upper().strip()
        email = parts[3].lower().strip()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        confirm_code = (student_id + "_" + course_name.upper().replace(" ", "-"))

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}")