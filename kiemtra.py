list_user = [{ "id":"CT007", "name": "Nguyen Quang Hai", "so_tran" : 10, "so_ban": 5, "kien_tao": 4, "hieu_suat": 33, "phong_do": "trụ cột đội bóng"}]

def display_user(user):
    if len(list_user) == 0:
        print("Danh sách rỗng")
    else:
        print("Danh sách cầu thủ")
        print("Mã | Ten | Số trận | Số bàn | Kiến tạo | Hiệu suất | Phong độ")
        for i, user in enumerate(list_user, start=1):
            print(f"{i}. {user["id"]}| {user["name"]} | {user["so_tran"]} | {user["so_ban"]} | {user["kien_tao"]} | {user["hieu_suat"]} | {user["phong_do"]}")

def add_user(user):
    while True:
        new_id = input("Nhập mã cầu thủ:").strip().upper()
        if new_id == "":
            print("Mã không để trống ")
            continue
        check_id = False
        for user in list_user:
            if user["id"] == new_id:
                check_id = True
                break
        if check_id:
            print("Nhập lại")
        else:
            break
        while True:
            new_name = input("Nhập tên cầu thủ:").strip()
            if new_name == "":
                print("Tên không để trống")
                continue
            try:
                new_so_tran = int(input("Nhập số trận:"))
                if new_so_tran == "":
                    print("Không để trống")
                    continue
                if not (new_so_ban >= 0 and new_so_tran < 50):
                    print("Phải nắm trong từ 0 đến 50")
                    continue
                new_so_ban = int(input("Nhập số bàn:"))
                if new_so_ban == "":
                    print("Không để trống")
                    continue
                new_kien_tao = int(input("Nhập số kiến tạo:"))
                if new_kien_tao == "":
                    print("Không để trống")
                    continue
            except ValueError:
                print("Không hợp lệ")
            
            new_hieu_suat = (new_so_tran) + (new_so_ban * 3) + (new_kien_tao * 2)
            if new_hieu_suat < 15:
                new_phong_do = "Cầnthanhlý/Chomượn"
            elif 15 <=new_hieu_suat < 30:
                new_phong_do = "Dựbịchiếnlược"
            elif 30 <= new_hieu_suat < 50:
                new_phong_do = "Trụcộtđộibóng"
            else:
                new_phong_do = "Ngôisaođẳngcấp"   
            
            new_user=[{
                "id": new_id,
                "name": new_name,
                "so_tran": new_so_tran,
                "so_ban": new_so_ban,
                "kien_tao": new_kien_tao,
                "hieu_suat": new_hieu_suat,
                "phong_do": new_phong_do
            }]    
            list_user.append(new_user)
            print("Thêm thành công")

            
def conut_user(user):
    count_ngoi_sao = 0
    count_tru_cot = 0
    count_du_bi = 0
    count_thanh_ly = 0
    for user in list_user:
        if user["hieu_suat"] > 50:
            count_ngoi_sao += 1
        elif 30 <=user["hieu_suat"] <50:
            count_tru_cot += 1
        elif 15 <= user["hieu_suat"] < 30:
            count_du_bi += 1
        else:
            count_thanh_ly += 1

            
            

while True:
    choice = int(input("""
1. Hiển thị danh sách cầu thủ
2. Tiếp nhận cầu thủ mới
3. Cập nhật thông tin và chỉ số
4. Xoá cầu thủ(Thanh lý hợp đồng)
5. Tìm kiếm cầu thủ
6. Thống kê phân loại phong độ
7. Đánh giá phong độ tự động
8. Thoát chương trình
Nhập chức năng:
"""))
    match choice:
        case 1:
            display_user(list_user)
        case 2:
            add_user(list_user)
        case 6:
            conut_user(list_user)
        case 8:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")