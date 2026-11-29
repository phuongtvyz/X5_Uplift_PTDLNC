# PHẠM VI BẰNG CHỨNG VÀ CÁC HẠN CHẾ CẦN CÔNG BỐ

## Minh chứng đã đóng gói

- Notebook REV02 chứa output các checkpoint được lưu.
- Bốn CSV nguồn được đóng gói **chỉ trong gói Drive riêng tư**.
- Ba CSV CP12: `cp12_final_prediction.csv`, `cp12_final_policy.csv`, `cp12_final_paired.csv`.
- CSV, hình CP13: chất lượng, provenance, nguồn gốc phiên bản, các bảng Chương 4.
- Bảng/biểu đồ CP14: AUUC/Qini mô tả và validation benchmark gap.
- Báo cáo REV03.

## Minh chứng chưa có trong gói tổng hợp tại thời điểm tạo

- Các model binary `.joblib` gốc từ `outputs/models/`.
- Tệp khóa `outputs/audit/cp12_frozen_spec.json` gốc.
- Nhiều CSV trung gian CP03–CP11 từ `outputs/tables/` và nhật ký audit chi tiết.
- Các metadata môi trường được khóa đầy đủ từ lần chạy tạo ra CP12.

**Giải pháp:** Mở `CP15_Export_Evidence_From_Drive.ipynb` bằng Colab và chạy DUY NHẤT cell CP15. Cell này chỉ đọc các thư mục `outputs` đã có và tạo ZIP + SHA256 inventory; không train, không chỉnh sửa model, không đọc LOCKED_TEST. Sao chép ZIP đó vào thư mục Google Drive nộp bài đã cấp quyền.

## Trạng thái học thuật

CP12 trong notebook REV02 đã được sửa sang cách đọc lại ba CSV từ lần chạy lịch sử, **không phải** kiểm định LOCKED_TEST độc lập. CP13 có kết quả kiểm tra số học 12/12 đạt, nhưng nguồn gốc phiên bản vẫn là `NOT_FULLY_VERIFIED` do hai RF calibrator khác mã băm bản khóa. Giữ trạng thái này trong báo cáo; không tự thay mã băm hay sửa kết quả để đạt PASS.

Thời gian chạy có thể thay đổi theo môi trường Colab. CP14 sử dụng validation và chỉ mang ý nghĩa mô tả, không tự chứng minh quan hệ nhân quả.
