saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
] 

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    print("=========================================================")
    
    choice_input = input("Nhập lựa chọn của bạn (1-7): ").strip() 
    if not choice_input.isdigit() : 
        print("Lỗi lựa chọn phải là số ")
        continue 
    choice = int(choice_input)
    match choice : 
        case 7:
            print("Thoát chương trình pái pai nhôsooooo")
            break 
        case 1: 
            print(" ---Xem danh sách sổ tiết kiệm--- ")
            if not saving_accounts: 
                print("Danh sách rỗng: không có dữ liệu")
            else: 
                for idx, account in enumerate(saving_accounts, 1): 
                     print(f"{idx}. Mã sổ: {account['account_id']} | "
                          f"Khách hàng: {account['customer_name']} | "
                          f"Số tiền gửi: {account['balance']} | "
                          f"Kỳ hạn: {account['term_months']} tháng | "
                          f"Lãi suất: {account['interest_rate']}%/năm | "
                          f"Trạng thái: {account['status']}")  
        case 2: 
            print(" ---Mở sổ tiết kiệm--- ")
            acc_id = input("Nhập mã sổ tiết kiệm: ").replace(" ", "").upper()
            if not acc_id:
                print("[Lỗi] Mã sổ tiết kiệm không được để trống!")
                continue
                
            duplicate_found = False
            for acc in saving_accounts:
                if acc['account_id'] == acc_id:
                    duplicate_found = True
                    break
            if duplicate_found:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue
                
            cust_name = input("Nhập tên khách hàng: ").strip()
            if not cust_name:
                print("Tên khách hàng không được để trống")
                continue
                
            input_balance = input("Nhập số tiền gửi: ").strip()
            if not input_balance.isdigit() or int(input_balance) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            balance = int(input_balance)
            
            input_term = input("Nhập kỳ hạn gửi theo tháng: ").strip()
            if not input_term.isdigit() or int(input_term) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            term_months = int(input_term)
            
            input_rate = input("Nhập lãi suất năm: ").strip()
            rate_valid = True
            if input_rate.count('.') <= 1 and input_rate.replace('.', '', 1).isdigit():
                rate = float(input_rate)
                if rate <= 0:
                    rate_valid = False
            else:
                rate_valid = False
                
            if not rate_valid:
                print("Lại suất không hợp lệ!")
                continue
                
            saving_accounts.append({
                "account_id": acc_id,
                "customer_name": cust_name,
                "balance": balance,
                "term_months": term_months,
                "interest_rate": rate,
                "status": "active"
            })
            print(f"[Thành công] Đã mở thành công sổ tiết kiệm {acc_id} cho khách hàng {cust_name}.")

        case "3":
            print("\n--- CẬP NHẬT THÔNG TIN SỔ TIẾT KIỆM ---")
            acc_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").replace(" ", "").upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc['account_id'] == acc_id:
                    found_account = acc
                    break
                    
            if not found_account:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
                
            if found_account['status'] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue
                
            new_name = input("Nhập tên khách hàng mới: ").strip()
            if not new_name:
                print("Tên khách hàng không được để trống")
                continue
                
            input_new_balance = input("Nhập số tiền gửi mới: ").strip()
            if not input_new_balance.isdigit() or int(input_new_balance) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            new_balance = int(input_new_balance)
            
            input_new_term = input("Nhập kỳ hạn mới theo tháng: ").strip()
            if not input_new_term.isdigit() or int(input_new_term) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            new_term = int(input_new_term)
            
            input_new_rate = input("Nhập lãi suất năm mới: ").strip()
            new_rate_valid = True
            if input_new_rate.count('.') <= 1 and input_new_rate.replace('.', '', 1).isdigit():
                new_rate = float(input_new_rate)
                if new_rate <= 0:
                    new_rate_valid = False
            else:
                new_rate_valid = False
                
            if not new_rate_valid:
                print("Lại suất không hợp lệ!")
                continue
                
            found_account['customer_name'] = new_name
            found_account['balance'] = new_balance
            found_account['term_months'] = new_term
            found_account['interest_rate'] = new_rate
            print(f"[Thành công] Đã cập nhật thông tin mới cho mã sổ {acc_id}.")

        case "4":
            print("\n--- TẤT TOÁN SỔ TIẾT KIỆM ---")
            acc_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").replace(" ", "").upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc['account_id'] == acc_id:
                    found_account = acc
                    break
                    
            if not found_account:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            if found_account['status'] == "closed":
                print("Sổ tiết kiệm này đã được tất toán trước đó.")
            else:
                found_account['status'] = "closed"
                print(f"[Thành công] Đã tất toán sổ tiết kiệm {acc_id}. Trạng thái hiện tại: closed.")

        case "5":
            print("\n--- TÍNH LÃI DỰ KIẾN ĐẾN HẠN ---")
            acc_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").replace(" ", "").upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc['account_id'] == acc_id:
                    found_account = acc
                    break
                    
            if not found_account:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            if found_account['status'] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
                
            interest = found_account['balance'] * found_account['interest_rate'] / 100 * found_account['term_months'] / 12
            total_receive = found_account['balance'] + interest
            
            print(f"Sổ tiết kiệm: {found_account['account_id']} | Khách hàng: {found_account['customer_name']}")
            print(f"- Tiền gốc gửi: {found_account['balance']} VND")
            print(f"- Tiền lãi dự kiến nhận được: {interest:.2f} VND")
            print(f"- Tổng số tiền nhận khi đến hạn: {total_receive:.2f} VND")

        case "6":
            print("\n--- KIỂM TRA ĐIỀU KIỆN RÚT TRƯỚC HẠN ---")
            acc_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").replace(" ", "").upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc['account_id'] == acc_id:
                    found_account = acc
                    break
                    
            if not found_account:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            if found_account['status'] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
                
            input_actual_months = input("Nhập số tháng thực gửi: ").strip()
            if not input_actual_months.isdigit() or int(input_actual_months) <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue
            actual_months = int(input_actual_months)
            
            if actual_months < found_account['term_months']:
                applied_rate = 0.5
                print("[Thông báo] Khách hàng rút TRƯỚC HẠN. Áp dụng lãi suất không kỳ hạn: 0.5%/năm.")
            else:
                applied_rate = found_account['interest_rate']
                print("[Thông báo] Khách hàng rút ĐÚNG/QUÁ HẠN. Áp dụng lãi suất ban đầu của sổ.")
                
            actual_interest = found_account['balance'] * applied_rate / 100 * actual_months / 12
            actual_total = found_account['balance'] + actual_interest
            
            print(f"Kết quả tính toán thực nhận (Thực gửi {actual_months} tháng):")
            print(f"- Tiền gốc: {found_account['balance']} VND")
            print(f"- Tiền lãi thực nhận: {actual_interest:.2f} VND")
            print(f"- Tổng tiền thực nhận: {actual_total:.2f} VND")

        case "7":
            print("\nCảm ơn bạn đã sử dụng Savings Account Management CLI của TechBank. Chúc một ngày tốt lành!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại") 