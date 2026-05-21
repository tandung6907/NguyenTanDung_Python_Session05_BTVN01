# Legacy code lặp: for month -> for branch (tháng ngoài, chi nhánh trong)
# => Nhập dữ liệu theo thứ tự: CN1-T1, CN2-T1, CN3-T1 | CN1-T2, CN2-T2...
# => In kết quả cũng sai thứ tự tương tự
#
# Yêu cầu nghiệp vụ: duyệt từng chi nhánh, trong mỗi chi nhánh duyệt từng tháng
# => Vòng ngoài phải là chi nhánh, vòng trong phải là tháng

branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

# Lưu trữ doanh thu: data[chi_nhanh][thang] = doanh_thu
data = {}

# NHẬP DỮ LIỆU: vòng ngoài = chi nhánh, vòng trong = tháng
for branch in range(1, branch_count + 1):
    data[branch] = {}
    print(f"Chi nhánh {branch}:")
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"  Tháng {month}: ")
        )
        data[branch][month] = revenue

print()
print("─" * 16 + " Kết quả " + "─" * 16)

# IN KẾT QUẢ: giữ nguyên thứ tự chi nhánh -> tháng
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: {data[branch][month]} triệu đồng")