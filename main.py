import os
import numpy as np
import pandas as pd

# ==========================================
# Ý 3: CÁC BÀI CODE PYTHON CƠ BẢN
# ==========================================


# 1. Hàm tính giai thừa (Ứng dụng xác định số mẫu kiểm toán)
def tinh_giai_thua(n):
    if n <= 0:
        return 1
    kq = 1
    for i in range(1, n + 1):
        kq *= i
    return kq


# 2. Hàm tính giá trị trung bình (Dùng để tìm ngưỡng biến động tài chính)
def tinh_trung_binh(danh_sach):
    if len(danh_sach) == 0:
        return 0
    return sum(danh_sach) / len(danh_sach)


# 3. Hàm tính lợi nhuận tích lũy sau 12 tháng (Kiểm tra doanh thu tài chính)
def tinh_loi_nhuan_12_thang(von_dau_tu, lai_suat_nam):
    lai_thang = lai_suat_nam / 12
    tong_tien = von_dau_tu
    for _ in range(12):
        tong_tien *= 1 + lai_thang
    return tong_tien - von_dau_tu


# ==========================================
# Ý 1 & 2: ĐỌC VÀ PHÂN TÍCH DATASET GIAN LẬN
# ==========================================
print("--- ĐANG ĐỌC VÀ XỬ LÝ DỮ LIỆU BÁO CÁO TÀI CHÍNH ---")

# Đường dẫn tới file dữ liệu bạn đã tải (Hãy đổi tên file cho đúng với file bạn tải về)
data_path = "data/financial_data.csv"

if os.path.exists(data_path):
    # Đọc dữ liệu bằng Pandas
    df = pd.read_csv(data_path)

    print("\n1. Xem 5 dòng đầu tiên của bộ dữ liệu:")
    print(df.head())

    print("\n2. Tổng quan về các cột dữ liệu:")
    print(df.info())

    # Giả sử trong tập dữ liệu có cột 'Total_Assets' (Tổng tài sản) hoặc 'Revenue' (Doanh thu)
    # Chúng ta sẽ tính giá trị trung bình bằng hàm tự viết ở trên để tìm thực thể bất thường
    if "Revenue" in df.columns:
        danh_sach_doanh_thu = df["Revenue"].dropna().tolist()
        doanh_thu_tb = tinh_trung_binh(danh_sach_doanh_thu)
        print(f"\n3. Doanh thu trung bình của các doanh nghiệp: {doanh_thu_tb:.2f}")

        # Gắn cờ Anomaly (Bất thường) nếu doanh thu cao vượt trội gấp 3 lần trung bình
        df["Gia_Toc_Bat_Thuong"] = df["Revenue"] > (doanh_thu_tb * 3)
        so_ca_nghi_van = df["Gia_Toc_Bat_Thuong"].sum()
        print(
            f" => Phát hiện {so_ca_nghi_van} doanh nghiệp có doanh thu cao bất thường!"
        )
    else:
        print("\n3. Không tìm thấy cột 'Revenue', hãy kiểm tra lại tên cột.")

else:
    print(
        f"\n[LỖI] Không tìm thấy file tại '{data_path}'. Hãy chắc chắn bạn đã tải dữ liệu bỏ vào đúng thư mục."
    )

# Chạy thử nghiệm các hàm cơ bản ý 3
print("\n--- CHẠY THỬ CÁC HÀM CƠ BẢN Ý 3 ---")
print(f"Giai thừa của 5 (C(5,1)): {tinh_giai_thua(5)}")
print(f"Lợi nhuận sau 12 tháng của 100 triệu (lãi 6%/năm): {tinh_loi_nhuan_12_thang(100, 0.06):.2f} triệu")
import os
from dotenv import load_dotenv

# Nạp các giá trị từ file .env vào hệ thống
load_dotenv()

# Lấy dữ liệu bảo mật ra bằng lệnh os.getenv
api_key = os.getenv("KAGGLE_API_KEY")
db_password = os.getenv("DATABASE_PASSWORD")

print("--- KIỂM TRA BẢO MẬT (.ENV) ---")
print(f"Mã API Key đã nạp thành công: {api_key}")
print(f"Mật khẩu hệ thống đã nạp thành công: {db_password}")
print("-" * 30 + "\n")

# (Tiếp tục các đoạn code đọc Pandas và hàm tính toán ở phía dưới...)
