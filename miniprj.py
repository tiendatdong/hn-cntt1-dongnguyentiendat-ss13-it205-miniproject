car = []
while True:
    print("==============================================")
    print("         QUẢN LÝ BÃI XE - SMART BANKING       ")
    print("==============================================")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã(id)")
    print("4. Xóa xe khỏi bãi(khi xe ra)")
    print("5. Thoát chương trình")
    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    except ValueError:
        print("Lựa chọn không hợp lệ")
        continue
    if choice == 1:
        print("Nhập xe mới vào bãi")
        while True:
            new_id = int(input("Nhập mã xe mới: "))
            if new_id == "":
                print("Mã xe không được để trống")
            else :
                break
        while True:
            new_type = input("Nhập kiểu xe mới: ")
            if new_type == "":
                print("Kiểu xe đang trống, vui lòng nhập lại")
            else:
                break
        while True:
            new_owner = input("Nhập tên chủ sở hữu xe: ")
            if new_owner == "":
                print("Chủ xe sở hữu không được trống")
            else:
                break
        new_car = {
            "id" : new_id,
            "type" : new_type,
            "owner" : new_owner
        }
        car.append(new_car)
        print("Đã thêm xe mới vào bãi")
        for c in car:
            print(f"{c['id']} | {c['type']} | {c['owner']}")
    elif choice == 2:
        if not car:
            print("Bãi xe đang trống")
        else:
            print("ID | Loại xe | Chủ xe")
            for c in car: 
                print(f"{c['id']} | {c['type']} | {c['owner']}")
    elif choice == 3:
        find_id = int(input("Nhập mã xe cần tìm kiếm: "))
        found = False
        for c in car:
            if c["id"] == find_id:
                found = True
                print("Đã tìm thấy mã xe, thông tin của xe đó là")
                print(f"{c['id']} | {c['type']} | {c['owner']}")
                break
            else:
                print("Không tìm thấy mã xe")
    elif choice == 4:
        delete_id = int(input("Nhập mã xe cần xóa: "))
        found = False
        for cr in car:
            if cr["id"] == delete_id:
                found = True
                print("Đã tìm thấy mã xe, tiến hành xóa xe khỏi bãi")
                car.remove(cr)
                print("Đã xóa thành công")
                for c in car:
                    print(f"{c['id']} | {c['type']} | {c['owner']}")
                break
            else:
                print("Không tìm thấy mã xe cần xóa")
    elif choice == 5:
        print("Thoát chương trình...")
        break