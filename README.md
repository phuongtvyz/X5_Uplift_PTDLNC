# HỒ SƠ MINH CHỨNG – PHÂN TÍCH DỮ LIỆU NÂNG CAO

**Đề tài:** Ứng dụng Uplift Modeling và tối ưu hóa phân bổ nguồn lực trong chiến dịch chăm sóc khách hàng thương mại điện tử: Nghiên cứu trên bộ dữ liệu X5 RetailHero.

## 1. Nội dung hồ sơ

- `notebooks/`: notebook đã lưu mã nguồn, kết quả chạy CP00–CP14 (các kết quả có sẵn trong notebook).
- `data/`: bốn CSV đầu vào X5 (chỉ có trong gói Drive riêng tư; cần kiểm tra điều kiện được phép chia sẻ).
- `outputs/cp12/`: ba CSV của phép kiểm định giữ riêng trong lần chạy trước; notebook REV02 **chỉ khôi phục các tệp này**, không tái tính LOCKED_TEST.
- `outputs/cp13/`: bảng kiểm tra chất lượng, dấu vết SHA-256, bảng phân tích và biểu đồ.
- `outputs/cp14/`: AUUC/Qini mô tả, Benchmark Gap, dữ liệu biểu đồ và hình minh họa.
- `report/`: bài tiểu luận REV03 (chỉ trong gói Drive).
- `audit/SHA256_MANIFEST.csv`: mã băm SHA-256 và dung lượng cho từng file có mặt trong gói; có thể dùng `python verify_manifest.py` để kiểm tra.
- `audit/MISSING_AND_LIMITATIONS.md`: các bằng chứng còn thiếu và giới hạn tái lập.
- `requirements_unpinned.txt`: thư viện chính. Phiên bản chính xác nên lấy từ môi trường Colab bằng CP15.

## 2. Cách xem minh chứng mà không chạy lại

Mở `notebooks/X5_Uplift_PTDLNC_REV02.ipynb` bằng Google Colab hoặc trình xem notebook (GitHub/Jupyter) và xem output đã lưu. Xem các CSV, hình ảnh và báo cáo ở `outputs/`. Các bảng CP12 đã được tính trong một lần kiểm định trước; đối chiếu công bố trong `audit/MISSING_AND_LIMITATIONS.md`.

## 3. Nếu muốn chạy lại CP00–CP11

1. Tải hoặc sao chép bốn CSV được phép sử dụng về thư mục `MyDrive/PTDLNC_X5_Uplift_Final_Essay/data/` trên Google Drive **của người chạy** (tên file chính xác `train.csv`, `test.csv`, `clients2.csv`, `products.csv`).
2. Tạo một **bản sao riêng** của thư mục dự án; không chạy trên thư mục đang lưu bằng chứng nghiên cứu lịch sử.
3. Cài môi trường với `requirements_unpinned.txt`, kiểm tra phiên bản các thư viện theo notebook và báo cáo CP15.
4. Chạy theo thứ tự CP00–CP11 trên bản sao. Kết quả tính toán mô hình có thể bị ảnh hưởng bởi môi trường/thư viện; khác biệt thời gian xử lý là bình thường.
5. **Không chạy lại CP12 cũ, không sử dụng LOCKED_TEST để chọn mô hình hoặc thay đổi chính sách.** REV02 đọc từ các CSV kiểm định đã lưu; điều này không cấu thành một phép tái lập CP12 độc lập.

## 4. Trạng thái kiểm toán và giới hạn

- Có ba CSV kiểm định CP12 đã lưu và đã đối chiếu số học.
- 12/12 kiểm tra số học ở CP13 đạt. Tại lần kiểm toán được cung cấp, 7/9 file mô hình khớp SHA-256 của bản khóa; hai calibrator RF không khớp.
- Trạng thái nguồn gốc phiên bản: `NOT_FULLY_VERIFIED`. Quyết định đề xuất triển khai: `NO_GO`.
- Tập dữ liệu được chia ngẫu nhiên, không chứng minh Out-of-Time; cơ chế phân bổ treatment chưa được xác minh. Chi phí can thiệp là chi phí mô phỏng.
- Bộ bằng chứng này **không khẳng định** mọi checkpoint đã được tái lập độc lập từ môi trường sạch.

## 5. Quyền truy cập

Google Colab notebook và thư mục dữ liệu Drive phải được chia sẻ **riêng biệt**. Chia sẻ notebook không tự động cấp quyền xem Drive cá nhân. Chủ sở hữu có thể cấp Viewer cho email của giảng viên trên một thư mục nộp bài tách biệt, với `General access: Restricted`.

Với GitHub, ưu tiên repository **private**, mời tài khoản GitHub giảng viên qua Collaborators. Không đưa dữ liệu nguồn lên repository công khai nếu chưa kiểm tra quyền tái phân phối.

## 6. Link do người nộp điền sau khi cấp quyền

- Google Colab notebook: [DÁN LINK]
- Thư mục Google Drive nộp minh chứng: [DÁN LINK]
- GitHub repository (tùy chọn): [DÁN LINK]
- Ngày kiểm tra quyền truy cập: [ĐIỀN NGÀY]

**Nguồn dữ liệu:** X5 RetailHero (ODS.ai). **Dữ liệu đầu vào:** `train.csv` (140.027 dòng); `test.csv` (60.012 dòng); `clients2.csv` (200.039 dòng); `products.csv` (43.038 dòng).
