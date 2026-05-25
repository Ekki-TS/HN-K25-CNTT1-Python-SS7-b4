# INPUT: Người dùng nhập số lượng phiếu đăng ký
number = int(input("Nhập số lượng phiếu đăng ký: "))
if number <= 0:
    # OUTPUT: Thông báo lỗi nếu số lượng <= 0
    print("Số lượng phiếu đăng ký không hợp lệ")

else:
    for i in range(1, number + 1):
        # OUTPUT: Hiển thị phiếu hiện tại
        print(f"\n Phiếu đăng ký thứ {i}")

        # INPUT: Người dùng nhập chuỗi đăng ký
        register = input("Nhập thông tin đăng ký: ").strip()
        parts = register.split("|")
        if len(parts) != 4:
            # OUTPUT: Thông báo dữ liệu không hợp lệ
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
        student_name = parts[0].title().strip()
        course_name = parts[1].title().strip()
        student_id = parts[2].upper().strip()

        email = parts[3].lower().strip()
        if "@" not in email:
            # OUTPUT: Thông báo email không hợp lệ
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        if len(student_id) < 5:
            # OUTPUT: Thông báo mã học viên không hợp lệ
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        confirm_code = (
            student_id + "_" + course_name.upper().replace(" ", "-"))

        # OUTPUT: Hiển thị kết quả chuẩn hóa
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}")
