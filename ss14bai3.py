students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


def validate_score(score):
    try:
        score = float(score)
        return 0 <= score <= 10
    except:
        return False


def find_student_by_id(student_list, student_id):
    for i in range(len(student_list)):
        if student_list[i]["student_id"] == student_id:
            return i
    return -1


def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for i in range(len(student_list)):
        student = student_list[i]

        print(
            f"{i + 1}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Toán: {student['math_score']} | "
            f"Anh: {student['english_score']}"
        )


def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()

        if find_student_by_id(student_list, student_id) == -1:
            break

        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")

    while True:
        name = input("Nhập tên học viên: ").strip().title()

        if name != "":
            break

        print("Tên học viên không được để trống!")

    while True:
        math_score = input("Nhập điểm Toán: ")

        if validate_score(math_score):
            math_score = float(math_score)
            break

        print("Điểm không hợp lệ, phải từ 0 đến 10!")

    while True:
        english_score = input("Nhập điểm Anh: ")

        if validate_score(english_score):
            english_score = float(english_score)
            break

        print("Điểm không hợp lệ, phải từ 0 đến 10!")

    student_list.append({
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    })

    print("Thêm học viên thành công!")


def update_score(student_list):
    student_id = input("Nhập mã học viên: ").strip().upper()

    index = find_student_by_id(student_list, student_id)

    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    while True:
        math_score = input("Nhập điểm Toán mới: ")

        if validate_score(math_score):
            math_score = float(math_score)
            break

        print("Điểm không hợp lệ!")

    while True:
        english_score = input("Nhập điểm Anh mới: ")

        if validate_score(english_score):
            english_score = float(english_score)
            break

        print("Điểm không hợp lệ!")

    student_list[index]["math_score"] = math_score
    student_list[index]["english_score"] = english_score

    print("Cập nhật thành công!")


def get_rank(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def evaluate_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for student in student_list:
        avg = (student["math_score"] + student["english_score"]) / 2

        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"ĐTB: {avg:.2f} | "
            f"Xếp loại: {get_rank(avg)}"
        )


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi")
    print("4. Đánh giá học lực")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            display_students(students)

        case "2":
            add_student(students)

        case "3":
            update_score(students)

        case "4":
            evaluate_students(students)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")