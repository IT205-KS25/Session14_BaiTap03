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

def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
    else:
        for i in range(len(student_list)):
            s = student_list[i]
            print(f"{i + 1}. Mã: {s['student_id']} | Tên: {s['name']} | Toán: {s['math_score']} | Anh: {s['english_score']}")


def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if student_id == "":
            print("Mã học viên không được để trống!")
        elif find_student_by_id(student_list, student_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip().title()
        if name == "":
            print("Tên học viên không được để trống!")
        else:
            break

    while True:
        math_str = input("Nhập điểm Toán: ")
        if validate_score(math_str):
            math_score = float(math_str)
            break
        else:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    while True:
        english_str = input("Nhập điểm Anh: ")
        if validate_score(english_str):
            english_score = float(english_str)
            break
        else:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")

def find_student_by_id(student_list, student_id):
    for i in range(len(student_list)):
        if student_list[i]["student_id"] == student_id:
            return i
    return -1

def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    index = find_student_by_id(student_list, student_id)

    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
    else:
        while True:
            math_str = input("Nhập điểm Toán mới: ")
            if validate_score(math_str):
                students[index]["math_score"] = float(math_str)
                break
            else:
                print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

        while True:
            english_str = input("Nhập điểm Anh mới: ")
            if validate_score(english_str):
                students[index]["english_score"] = float(english_str)
                break
            else:
                print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

        print("Cập nhật điểm thành công!")



def validate_score(score_input):
    if score_input == "":
        return False
    if score_input.isdigit() == False:
        # kiểm tra số thập phân như "8.5"
        parts = score_input.split(".")
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            score = float(score_input)
            if score < 0 or score > 10:
                return False
            return True
        return False
    score = float(score_input)
    if score < 0 or score > 10:
        return False
    return True


def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


def evaluate_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
    else:
        for s in student_list:
            average = (s["math_score"] + s["english_score"]) / 2
            rank = get_rank(average)
            print(f"Mã: {s['student_id']} | Tên: {s['name']} | ĐTB: {average} | Xếp loại: {rank}")


while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        update_score(students)
    elif choice == "4":
        evaluate_students(students)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")