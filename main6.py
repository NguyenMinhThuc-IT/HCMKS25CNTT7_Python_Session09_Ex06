branch_names = [
    "Highlands Nhà Thờ", 
    "Highlands Bà Triệu", 
    "Highlands Nguyễn Du", 
    "Highlands Landmark 81", 
    "Highlands Trần Hưng Đạo"
]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    user_choice = input("Nhập lựa chọn của bạn (1-4): ")

    if user_choice not in ["1", "2", "3", "4"]:
        print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")
        continue

    if user_choice == "1":
        print("\n" + "="*65)
        print(f"{'TÊN CHI NHÁNH':<25}{'DOANH THU (VNĐ)':<20}{'CHỈ TIÊU'}")
        print("-"*65)
        
        for index in range(len(branch_names)):
            if target_achieved[index]:
                status_text = "Đạt"
            else:
                status_text = "Không Đạt"
            print(f"{branch_names[index]:<25}{daily_revenues[index]:<20,}{status_text}")
            
        print("-"*65)
        total_revenue = sum(daily_revenues)
        print(f"{'TỔNG DOANH THU HỆ THỐNG:':<25}{total_revenue:<20,}VNĐ")
        print("="*65)

    elif user_choice == "2":
        print("\n--- KẾT QUẢ THỐNG KÊ DOANH THU CỰC ĐẠI / CỰC TIỂU ---")
        
        max_revenue = max(daily_revenues)
        max_index = daily_revenues.index(max_revenue)
        max_branch = branch_names[max_index]
        
        min_revenue = min(daily_revenues)
        min_index = daily_revenues.index(min_revenue)
        min_branch = branch_names[min_index]
        
        print(f"* Chi nhánh có doanh thu CAO NHẤT: {max_branch} ({max_revenue:,} VNĐ)")
        print(f"* Chi nhánh có doanh thu THẤP NHẤT: {min_branch} ({min_revenue:,} VNĐ)")

    elif user_choice == "3":
        print("\n--- BÁO CÁO CƠ SỞ CHƯA ĐẠT CHỈ TIÊU KINH DOANH ---")
        
        failed_branches = []
        for index in range(len(target_achieved)):
            if not target_achieved[index]:
                failed_branches.append(branch_names[index])
                
        print("Danh sách failed_branches truyền sang bộ phận nhân sự:")
        print(failed_branches)

    elif user_choice == "4":
        print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break