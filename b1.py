# branch_count = int( input("Nhập số lượng chi nhánh: "))
# month_count = 3

# for month in range(1, month_count + 1):
# for branch in range(1, branch_count + 1):
# revenue = int(
# input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")

# for month in range(1, month_count + 1):
# for branch in range(1, branch_count + 1):
# print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đông")

# Vòng lặp ngoài đang duyệt theo tháng trước, sau đó mới duyệt theo chi nhánh

# Điều này làm dữ liệu được nhập và hiển thị theo kiểu
# Tháng 1:
#     Chi nhánh 1
#     Chi nhánh 2
#     ...
# Tháng 2:
#     Chi nhánh 1
#     Chi nhánh 2

# Trong khi yêu cầu nghiệp vụ cần
# Chi nhánh 1:
#     Tháng 1
#     Tháng 2
#     Tháng 3

# Chi nhánh 2:
#     Tháng 1
#     Tháng 2
#     Tháng 3

# Theo yêu cầu nghiệp vụ
# Vòng lặp ngoài nên duyệt theo chi nhánh
# Vòng lặp trong nên duyệt theo tháng
# Vì hệ thống cần gom toàn bộ doanh thu của từng chi nhánh lại với nhau

# Code hoàn chỉnh
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):

    print(f"\nChi nhánh {branch}:")

    for month in range(1, month_count + 1):

        revenue = int(
            input(f"Nhập doanh thu tháng {month}: ")
        )

        print(
            f"Tháng {month}: {revenue} triệu đồng"
        )