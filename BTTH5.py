# ==========================================
# HỆ THỐNG KIỂM TOÁN DOANH THU RIKKEI STORE
# ==========================================

# ==========================================
# KHỞI TẠO BIẾN
# ==========================================

total_revenue = 0
invoice_count = 0
large_invoice_count = 0

# ==========================================
# VÒNG LẶP NHẬP HÓA ĐƠN
# ==========================================

while True:

    print("\n========== NHẬP HÓA ĐƠN ==========")

    invoice_value = int(input(
        "Nhập giá trị hóa đơn (VND): "
    ))

    # ======================================
    # XỬ LÝ DOANH THU
    # ======================================

    total_revenue += invoice_value

    invoice_count += 1

    # ======================================
    # KIỂM TRA HÓA ĐƠN LỚN
    # ======================================

    if invoice_value >= 1000000:

        large_invoice_count += 1

    # ======================================
    # HỎI TIẾP TỤC
    # ======================================

    user_choice = input(
        "\nNhập hóa đơn tiếp theo?\n"
        "Nhấn Enter để tiếp tục\n"
        "Nhập K để kết thúc: "
    )

    # ======================================
    # KIỂM TRA DỪNG
    # ======================================

    if user_choice == "K" or user_choice == "k":

        break

# ==========================================
# TÍNH TỶ LỆ HÓA ĐƠN LỚN
# ==========================================

if invoice_count == 0:

    large_invoice_rate = 0

else:

    large_invoice_rate = (
        large_invoice_count / invoice_count
    ) * 100

# ==========================================
# IN BÁO CÁO TỔNG KẾT
# ==========================================

print("\n========== BÁO CÁO TỔNG KẾT ==========")

print(f"Tổng doanh thu: {total_revenue} VND")

print(f"Tổng số hóa đơn: {invoice_count}")

print(
    f"Tỷ lệ hóa đơn lớn: "
    f"{large_invoice_rate:.2f}%"
)