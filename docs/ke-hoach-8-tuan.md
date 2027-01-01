# Kế hoạch triển khai 8 tuần — Đề tài OS_SCH_03

- **Đề tài:** Priority Scheduling: Non-preemptive và Preemptive
- **Giảng viên hướng dẫn:** Phan Thị Hồng Nhung
- **Người lập kế hoạch (Thành viên 1):** Đổng Thành Nhân
- **Quy mô:** 8 tuần · 6 gói công việc (TV1–TV6)

## 1. Bảng lộ trình 8 tuần

| Tuần | Mốc (Milestone) | Nhiệm vụ cụ thể | Sản phẩm bàn giao (Deliverables) | Phụ trách chính |
|---|---|---|---|---|
| **Tuần 1** | Khởi tạo dự án | Tạo Git repo, quy ước nhánh (`main`/`dev`/`feat/*`), thống nhất yêu cầu `OS_SCH_03`, quy ước ưu tiên (số nhỏ = cao), giả định và tie-breaking. | Repo Git + `README.md` + `docs/ke-hoach-8-tuan.md` | **Thành viên 1**  |
| **Tuần 2** | Mô hình & Dữ liệu CSV | Thiết kế cấu trúc `Process`, vẽ sơ đồ mô hình (`.drawio`), cài đặt đọc/ghi CSV, lọc dữ liệu sai và viết unit test dữ liệu. | `src/models.py`, `src/csv_io.py`, `data/*.csv`, `docs/so-do-mo-hinh.drawio` | **Thành viên 1** |
| **Tuần 3** | Lõi Non-preemptive | Cài đặt Priority Non-preemptive, xử lý CPU rảnh (`IDLE`), viết pseudocode, flowchart và trace tay Ready Queue. | `src/non_preemptive.py` + Mục 2 (Non-preemptive) + Q2 | **Thành viên 2** |
| **Tuần 4** | Lõi Preemptive & Stress Test | Cài đặt Preemptive (ngắt, `remaining_time`, `context_switch`), tối ưu Min-Heap Event-Driven, chạy Stress Test `N=100..5000`. | `src/preemptive.py`, `tests/stress_test.py` + Mục 2 (Preemptive) + Q2/Q6 | **Thành viên 3** |
| **Tuần 5** | Starvation, Aging & Đánh giá | Xây dựng kịch bản Starvation, cài Aging, tính WT/TAT/RT, phân tích độ phức tạp và so sánh 2 biến thể trên cùng dữ liệu. | `src/aging_metrics.py` + Mục 5 + Q5 | **Thành viên 4** |
| **Tuần 6** | Giao diện GUI & Trực quan hóa | Làm GUI, vẽ Gantt Chart, hiển thị Ready Queue từng bước, cập nhật `README.md` hướng dẫn chạy. | `src/gui_visualizer.py`, `main.py`, `README.md` + Mục 3 + Q4 | **Thành viên 5** |
| **Tuần 7** | Kiểm thử toàn diện & Sửa lỗi | Tính tay Expected, chạy test thường/biên/dễ sai, lập Test Report so sánh Expected vs Actual, log bug và xác minh sửa lỗi. | `tests/test_scheduler.py`, Test Report + Bug Log + Mục 4 + Q3 | **Thành viên 6** + Cả nhóm |
| **Tuần 8** | Tổng hợp báo cáo & Bảo vệ | Ghép báo cáo `.docx`, làm slide, kiểm tra trích dẫn, luyện phản biện Q1–Q6, merge `dev → main` và nộp bài. | Báo cáo `.docx`, Slide `.pptx`, bản phát hành `v1.0` | **TV6** & **TV1** + Cả nhóm |

## 2. Quy ước quản lý nhánh Git & Pull Request
- `main`: Chỉ chứa mã nguồn đã vượt qua 100% unit test.
- `dev`: Nhánh tích hợp chung cuối mỗi tuần.
- Nhánh tính năng: `feat/tv1-data-csv`, `feat/tv2-non-preemptive`, `feat/tv3-preemptive-stress`, `feat/tv4-aging-eval`, `feat/tv5-gui`, `feat/tv6-tests-report`.
- Quy tắc merge: Mọi Pull Request cần ít nhất **1 thành viên khác review** và chạy thành công `python -m unittest discover -s tests -v`.

## 3. Kiểm soát rủi ro tiến độ
- **Chốt chuẩn giao diện dữ liệu (Data Contract) vào cuối Tuần 2:** TV2–TV5 dùng chung lớp `Process` và `ScheduleResult` trong `src/models.py` để tránh xung đột cấu trúc.
- **Đóng băng tính năng (Code Freeze) cuối Tuần 6:** Dành trọn Tuần 7–8 cho kiểm thử, sửa lỗi và hoàn thiện báo cáo/slide.
