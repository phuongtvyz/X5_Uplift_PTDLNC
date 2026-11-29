# ỨNG DỤNG UPLIFT MODELING VÀ TỐI ƯU HÓA PHÂN BỔ NGUỒN LỰC TRONG CHIẾN DỊCH CHĂM SÓC KHÁCH HÀNG THƯƠNG MẠI ĐIỆN TỬ

**Nghiên cứu trên bộ dữ liệu X5 Uplift Valid (X5 RetailHero)**  
**Học phần:** Phân tích dữ liệu nâng cao — Chương trình đào tạo thạc sĩ  
**Hình thức thực hiện:** Phân tích định lượng bằng Python trên Google Colab

## 1. Giới thiệu nghiên cứu

Trong các chiến dịch chăm sóc khách hàng, việc ưu tiên những người có xác suất mua hàng cao không nhất thiết tạo ra kết quả tăng thêm tương ứng với ngân sách đã sử dụng. Xuất phát từ vấn đề này, tôi thực hiện nghiên cứu nhằm đánh giá khả năng kết hợp **Uplift Modeling** với tối ưu hóa toán học để lựa chọn khách hàng nhận truyền thông trong điều kiện nguồn lực giới hạn.

Trọng tâm của nghiên cứu không chỉ là dự báo khách hàng có khả năng phản hồi mà còn là kiểm tra liệu phương án tối ưu theo **uplift dự báo** có cải thiện **giá trị chính sách ước lượng** so với cách lựa chọn dựa trên xác suất phản hồi hay không. Quy trình thực nghiệm được thiết kế theo hướng có thể đối chiếu dữ liệu, mã nguồn, kết quả và các điều kiện kiểm soát trước khi đề xuất ứng dụng.

## 2. Mục tiêu và câu hỏi nghiên cứu

Nghiên cứu tập trung vào ba câu hỏi:

- **RQ1:** Mô hình T-learner có khả năng dự báo và xếp hạng tác động tăng thêm của hoạt động truyền thông như thế nào trên bộ dữ liệu X5 RetailHero?
- **RQ2:** Trong điều kiện ngân sách và chi phí can thiệp không đồng nhất, phương pháp Mixed-Integer Linear Programming (MILP) có cải thiện tổng uplift dự báo so với các phương pháp Greedy hay không?
- **RQ3:** Chính sách MILP LR có tạo ra giá trị tăng thêm theo Doubly Robust (DR) cao hơn chính sách Response-based sau khi áp dụng Guardrails hay không, và có đáp ứng các điều kiện đề xuất phát hành không?

## 3. Dữ liệu và phương pháp

Tôi sử dụng bộ dữ liệu **X5 RetailHero Uplift Modeling** với **140.027 quan sát có nhãn** từ `train.csv`, kết hợp các đặc điểm khách hàng được chọn lọc từ `clients2.csv`. Dữ liệu được chia thành bốn tập: TRAIN (84.015), VAL_CAL (14.003), VAL_EVAL (14.003) và LOCKED_TEST (28.006). Hai tệp `test.csv` và `products.csv` được kiểm toán nhưng không đưa vào mô hình chính.

Trên cơ sở dữ liệu này, nghiên cứu triển khai **T-learner** bằng Logistic Regression (LR) và Random Forest (RF), hiệu chỉnh xác suất bằng Platt scaling, và sử dụng **Augmented Inverse Probability Weighting / Doubly Robust (AIPW/DR)** để đánh giá tác động, giá trị chính sách theo các giả định nhận dạng cần thiết. Các phương án phân bổ được xây dựng bằng Greedy và MILP dưới ràng buộc ngân sách, số lượt can thiệp; chi phí can thiệp được **mô phỏng** ở ba mức. Sau tối ưu hóa, Action Router, Guardrails và Release Gates được kiểm tra ở môi trường ngoại tuyến.

Phần mở rộng CP14 tính AUUC/Qini trên tập validation và khoảng cách so với chính sách tham chiếu (*Validation Benchmark Gap*) để bổ sung góc nhìn về khả năng xếp hạng và đánh giá quyết định. Các đại lượng này được diễn giải theo phạm vi mô tả, **không đồng nhất với bằng chứng nhân quả hoặc true causal regret**.

## 4. Kết quả chính

Kết quả thực nghiệm cho thấy LR đạt ROC-AUC **0,5439** trên LOCKED_TEST, phản ánh khả năng phân biệt kết quả mua hàng còn hạn chế. Trong kịch bản validation có chi phí không đồng nhất, MILP LR cải thiện khoảng **5,97% tổng uplift dự báo** so với Greedy xếp hạng theo tỷ lệ uplift/chi phí. Tuy nhiên, cải thiện theo hàm mục tiêu dự báo chưa chuyển thành lợi thế rõ ràng về giá trị chính sách.

Trên **28.006 quan sát** thuộc LOCKED_TEST, chênh lệch DR giữa chính sách MILP LR (Challenger) và Response-based (Current) **sau Guardrails** là **+0,0155 điểm phần trăm**, với khoảng tin cậy 95% từ **−0,3051 đến +0,3394 điểm phần trăm**. Khoảng tin cậy chứa giá trị 0, vì vậy chưa có đủ bằng chứng thống kê để khẳng định Challenger tốt hơn Current. Trên VAL_EVAL, chính sách Response-based cũng đứng đầu trong so sánh AUUC/Qini mô tả của CP14.

Từ các bằng chứng hiện có, nghiên cứu giữ **quyết định `NO_GO`** đối với việc đề xuất phát hành chính sách. Kết luận này chỉ áp dụng cho thiết kế thực nghiệm và bộ dữ liệu đang xét; không phải kết luận rằng MILP hoặc Uplift Modeling không có giá trị trong mọi bối cảnh.

## 5. Mã nguồn và hồ sơ kết quả

Repository lưu mã Python, các kết quả đã xuất và minh chứng kiểm toán để có thể đối chiếu với bài tiểu luận:

```text
X5_Uplift_PTDLNC/
├── README.md
├── notebooks/
│   └── X5_Uplift_PTDLNC_REV02.ipynb
├── outputs/
│   ├── cp12/                  # Ba CSV kết quả kiểm định đã lưu
│   ├── cp13/                  # Bảng kiểm toán, kết quả và hình minh họa
│   ├── cp14/                  # AUUC/Qini, Benchmark Gap và dữ liệu đường cong
│   └── figures/               # Sơ đồ quy trình nghiên cứu
├── audit/
│   ├── SHA256_MANIFEST.csv
│   └── MISSING_AND_LIMITATIONS.md
├── tools/
│   └── CP15_Export_Evidence_From_Drive.ipynb
├── requirements_unpinned.txt
└── verify_manifest.py
```

- [Notebook Python và các output đã lưu](notebooks/X5_Uplift_PTDLNC_REV02.ipynb)
- [Kết quả so sánh chính sách trên LOCKED_TEST](outputs/cp12/cp12_final_paired.csv)
- [Báo cáo nguồn gốc và giới hạn kiểm toán CP13](outputs/cp13/cp13_provenance_report.json)
- [Bảng AUUC/Qini trên validation](outputs/cp14/cp14_auuc_qini_validation.csv)
- [Bảng Validation Benchmark Gap](outputs/cp14/cp14_validation_benchmark_gap.csv)
- [Biểu đồ đường uplift trên validation](outputs/cp14/cp14_validation_auuc_curves.png)
- [Danh mục minh chứng chưa đầy đủ và giới hạn tái lập](audit/MISSING_AND_LIMITATIONS.md)

Các tệp CSV dữ liệu nguồn, mô hình nhị phân và bản báo cáo Word được quản lý **ngoài repository công khai** trong bộ hồ sơ Google Drive dành riêng cho việc kiểm tra học thuật. Việc cấp quyền truy cập các tệp này được thực hiện riêng, phù hợp với điều kiện sử dụng và chia sẻ dữ liệu.

## 6. Hướng dẫn kiểm tra và khả năng tái lập

**Kiểm tra kết quả đã thực hiện.** Có thể mở notebook trực tiếp trên GitHub hoặc bằng Google Colab để xem code và output đã lưu, sau đó đối chiếu với các bảng ở `outputs/`. File `audit/SHA256_MANIFEST.csv` ghi nhận mã băm của các tệp trong repository; lệnh `python verify_manifest.py` giúp kiểm tra tính toàn vẹn của những tệp đó.

**Chạy lại phần huấn luyện và đánh giá trên validation.** Cần chuẩn bị bốn tệp dữ liệu `train.csv`, `test.csv`, `clients2.csv`, `products.csv` trong thư mục `MyDrive/PTDLNC_X5_Uplift_Final_Essay/data/` của tài khoản Google Drive dùng để thực thi, đồng thời kiểm tra các phiên bản thư viện được sử dụng. Nên thực hiện trên **bản sao riêng** của dự án để tránh ghi đè hồ sơ thực nghiệm. Các checkpoint CP00–CP11 có thể được thực hiện theo trình tự trong notebook; thời gian tính toán phụ thuộc môi trường Colab.

**Phạm vi kiểm định CP12–CP13.** Notebook REV02 **đọc lại ba CSV CP12 được lưu từ lần thực nghiệm trước**, thay vì thực hiện một lần kiểm định LOCKED_TEST độc lập mới. CP13 có **12/12 phép kiểm tra số học đạt**, nhưng chỉ **7/9 mã băm mô hình khớp** với bản khóa; hai bộ hiệu chỉnh RF chưa khớp. Vì vậy, trạng thái kiểm toán được công bố là **`NOT_FULLY_VERIFIED`**, không phải tái lập hoàn toàn. Những giới hạn này được trình bày chi tiết trong hồ sơ kiểm toán và bài tiểu luận.

## 7. Giới hạn nghiên cứu

Kết quả được xây dựng trên dữ liệu X5 RetailHero, không phải dữ liệu thực tế của một doanh nghiệp thương mại điện tử Việt Nam. Cơ chế phân bổ treatment và mốc thời gian can thiệp chưa được xác minh đầy đủ; các tập dữ liệu được chia ngẫu nhiên, **không phải kiểm định Out-of-Time**. Do đó, các ước lượng AIPW/DR phụ thuộc vào giả định nhận dạng nhân quả, còn các chỉ số AUUC/Qini trong CP14 chỉ có ý nghĩa mô tả. Chi phí, ngân sách và các bước kiểm soát phát hành đều được khảo sát trong môi trường mô phỏng ngoại tuyến.

Tôi công bố mã nguồn và các kết quả kiểm tra trong repository này nhằm tạo điều kiện đối chiếu phương pháp và số liệu của bài tiểu luận. **Phạm vi minh chứng và các hạn chế tái lập được giữ nguyên theo kết quả kiểm toán**, không điều chỉnh để tạo ra kết luận thuận lợi hơn cho chính sách đề xuất.
