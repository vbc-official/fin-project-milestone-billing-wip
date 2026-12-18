---
name: fin-project-milestone-billing-wip
description: >-
  Kích hoạt khi: Doanh nghiệp dự án liên tục bị kẹt vốn dù doanh thu hợp đồng lớn do phải ứng tiền mua vật tư, trả thầu phụ trước khi được nghiệm thu. Quản trị tài chính và dòng tiền cho doanh nghiệp làm theo dự án (Xây lắp, Cơ điện, Thiết kế nội thất, Gia công phần mềm/SI) thông qua kiểm soát chi phí dở dang (WIP), lập hóa đơn theo mốc nghiệm thu (Milestone Billing) và tránh âm dòng tiền dự án. Đầu ra: Bảng Báo cáo Dự án dở dang (Monthly WIP Schedule) cho toàn bộ dự án đang chạy.
---

# Kiểm soát dòng tiền dự án theo mốc nghiệm thu và dở dang (WIP)

> **Nhóm chuyên môn:** Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn | **Repository:** `vbc-official/fin-project-milestone-billing-wip`

## 1. Khi nào kích hoạt
- Doanh nghiệp dự án liên tục bị kẹt vốn dù doanh thu hợp đồng lớn do phải ứng tiền mua vật tư, trả thầu phụ trước khi được nghiệm thu.
- Thiếu theo dõi lãi/lỗ thực tế của từng dự án đang chạy (Job Costing), đến khi quyết toán xong mới phát hiện dự án bị lỗ nặng.
- Cần kiểm soát chênh lệch giữa tiến độ thi công thực tế, doanh thu ghi nhận và lịch xuất hóa đơn thu tiền.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Chuẩn mực Kế toán Việt Nam VAS 15 (Hợp đồng xây dựng) và Thông tư 200/2014/TT-BTC (TK 154 Chi phí SXKD dở dang, TK 337 Thanh toán theo tiến độ kế hoạch).
- Luật Thuế GTGT và Nghị định 123/2020/NĐ-CP (thời điểm xuất hóa đơn đối với hoạt động xây dựng, lắp đặt là thời điểm nghiệm thu, bàn giao công trình/hạng mục).
- Phương pháp Quản trị giá trị thu được (Earned Value Management - EVM) và báo cáo WIP (Work-in-Progress) chuẩn ngành dự án.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hợp đồng & Dự toán ngân sách dự án** | Giá trị hợp đồng, lịch tạm ứng, các mốc nghiệm thu thanh toán (Milestones), tỷ lệ giữ lại bảo hành (Retention 5-10%) và tổng dự toán chi phí. |
| **Chi phí thực tế phát sinh (Actual Cost)** | Chi phí vật tư, nhân công trực tiếp, máy thi công, thầu phụ đã tập hợp cho từng mã dự án (TK 154). |
| **Báo cáo tiến độ thực tế (% Completion)** | Tỷ lệ hoàn thành khối lượng công việc thực tế được xác nhận bởi Quản lý dự án/Kỹ sư. |
| **Lịch sử xuất hóa đơn & Thu tiền** | Tổng giá trị đã nghiệm thu, đã xuất hóa đơn GTGT và tiền thực thu từ chủ đầu tư. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Thiết lập Mã dự án (Project Code) và Ngân sách gốc (Cost Baseline)
  - Cấp mã theo dõi riêng cho từng hợp đồng/dự án ngay từ lúc ký để hạch toán tách bạch toàn bộ chi phí vật tư, nhân công, thầu phụ.
  - Khóa Bảng dự toán chi phí gốc (Target Budget) làm chuẩn đối chiếu biến động chi phí trong suốt quá trình thi công.

### Bước 2: Thiết kế cấu trúc thanh toán theo mốc (Milestone Billing) tối ưu dòng tiền
  - Đàm phán lịch thanh toán giúp dòng tiền dự án dương hoặc trung tính: Tạm ứng ký hợp đồng (20-30%), thanh toán theo mốc hoàn thành vật tư/lắp đặt, giảm tỷ lệ giữ lại bảo hành (hoặc thay bằng Bảo lãnh bảo hành ngân hàng).
  - Đồng bộ điều khoản thanh toán với thầu phụ (Back-to-back Payment) để không phải ứng vốn quá nhiều.

### Bước 3: Lập Báo cáo Dự án dở dang (WIP Report) hàng tháng
  - Tính Doanh thu ước tính theo tiến độ (% Hoàn thành = Chi phí thực tế / Tổng chi phí ước tính mới nhất) và so sánh với Số tiền đã xuất hóa đơn.
  - Phân tách rõ trạng thái từng dự án: Under-billed (đã làm nhiều nhưng chưa nghiệm thu xuất hóa đơn -> nguy cơ kẹt dòng tiền) và Over-billed (đã thu tiền trước tiến độ).

### Bước 4: Kiểm soát phát sinh ngoài hợp đồng (Variation Orders - VO)
  - Bắt buộc lập Phụ lục/Xác nhận khối lượng phát sinh (VO) có chữ ký chủ đầu tư TRƯỚC khi thi công phần việc ngoài phạm vi.
  - Cập nhật ngay các VO đã duyệt vào Tổng giá trị hợp đồng và Dự toán chi phí để tính lại biên lợi nhuận dự kiến.

### Bước 5: Đo lường Lợi nhuận dự kiến khi hoàn thành (EAC) và Quyết toán
  - Tính Chi phí ước tính khi hoàn thành (EAC = Chi phí đã chi + Chi phí còn lại để hoàn tất) để cảnh báo sớm nguy cơ vượt dự toán (Cost Overrun).
  - Theo dõi sát hạn thu hồi khoản tiền giữ lại bảo hành (Retention) sau khi hết thời gian bảo hành 12-24 tháng.

## 5. Công thức & Quy tắc kiểm soát
- % Hoàn thành (Cost-to-Cost) = Chi phí thực tế lũy kế / Tổng chi phí dự kiến khi hoàn thành (EAC).
- Doanh thu ghi nhận lũy kế = % Hoàn thành x Tổng giá trị hợp đồng đã điều chỉnh VO.
- Under-billing (Tài sản dở dang chưa xuất HĐ) = Doanh thu ghi nhận lũy kế - Tổng giá trị đã xuất hóa đơn (nếu > 0).
- Over-billing (Người mua trả trước theo tiến độ) = Tổng giá trị đã xuất hóa đơn - Doanh thu ghi nhận lũy kế (nếu > 0).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Thi công phần phát sinh (VO) theo lời hứa miệng của chủ đầu tư rồi đến lúc quyết toán bị từ chối thanh toán, mất trắng chi phí.
- [!] Để tỷ lệ Under-billing (làm xong không chịu làm hồ sơ nghiệm thu xuất hóa đơn) kéo dài nhiều tháng làm tắc nghẽn dòng tiền toàn công ty.
- [!] Không theo dõi khoản tiền giữ lại bảo hành 5-10% (Retention) dẫn đến bỏ quên không đòi khi hết hạn bảo hành.

### Checklist đầu ra bắt buộc
- [ ] Bảng Báo cáo Dự án dở dang (Monthly WIP Schedule) cho toàn bộ dự án đang chạy.
- [ ] Biểu đồ Dòng tiền từng dự án (Project Cash Flow Curve) theo dõi trạng thái Tự tài trợ vs Âm vốn.
- [ ] Quy trình kiểm soát Phát sinh ngoài hợp đồng (Variation Order Control).
- [ ] Sổ theo dõi hạn nghiệm thu mốc (Milestone Tracker) và hạn thu hồi tiền giữ lại bảo hành (Retention Tracker).
