# Phân tích:
# - Nhập số lượng hóa đơn thực tế của ca làm việc.
# - Sử dụng vòng lặp 'for' kết hợp hàm 'range' để thu thập dữ liệu.
# - Tìm kiếm giá trị biên cao nhất (Max) và thấp nhất (Min) theo thời gian thực.

total_bills = int(input("Nhập số lượng hóa đơn trong ca: "))
max_bill = ""
min_bill = ""

for i in range(1, total_bills + 1):
    bill_value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    
    if i == 1:
        max_bill = bill_value
        min_bill = bill_value
    else:
        if bill_value > max_bill:
            max_bill = bill_value
        if bill_value < min_bill:
            min_bill = bill_value

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_bill} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min_bill} VND")