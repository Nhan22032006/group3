# OS_SCH_03 — Priority Scheduling: Non-preemptive và Preemptive

> **Đồ án môn Hệ điều hành** — Đại học Giao thông Vận tải TP. Hồ Chí Minh (**UTH**), Viện CNTT & Điện, Điện tử  
> **Mã học phần:** `010112500103` · **Giảng viên hướng dẫn:** Phan Thị Hồng Nhung  
> **Repository:** https://github.com/Nhan22032006/group3  
> **Phụ trách phần Mô hình & Dữ liệu (Thành viên 1):** **Đổng Thành Nhân**

## 1. Phạm vi đóng góp của Thành viên 1 (Mô hình & Dữ liệu)
- Khởi tạo Repository Git chuẩn, thiết lập nhánh `main` / `dev`, lập **kế hoạch 8 tuần** và **bảng theo dõi tiến độ** nhóm.
- Thiết kế cấu trúc dữ liệu tiến trình **PCB mô phỏng (`Process`)**, `GanttSegment`, `StepSnapshot`, `ScheduleResult` và khóa **tie-breaking 3 tầng** `(effective_priority, arrival_time, pid)`.
- Cài đặt bộ **đọc/ghi CSV** (`UTF-8 BOM`), hỗ trợ chế độ `strict` & `lenient`, tự động phát hiện và ghi log **5 dạng dữ liệu sai** (thiếu header, PID rỗng/trùng, sai kiểu số nguyên, vi phạm miền `AT >= 0, BT > 0, Pri >= 0`, tệp rỗng).
- Vẽ **sơ đồ mô hình hệ thống** (`.drawio`), đặc tả Input/Output, giả định mô phỏng và quy tắc tie-breaking.
- Hoàn thiện phần báo cáo Word của Thành viên 1 (Trang bìa UTH, Tóm tắt, Mục 1, Mục 6, trả lời **Q1** và **phần kế hoạch Q6**).

## 2. Cấu trúc Repository hiện tại

```text
group3/
├── .gitignore
├── README.md
├── data/
│   ├── sample_normal.csv                  # Dataset A: 5 tiến trình (preemption + tie-break + IDLE)
│   ├── sample_starvation.csv              # Dataset B: 8 tiến trình (kịch bản Starvation)
│   └── sample_invalid.csv                 # Bộ dữ liệu chứa 5 dạng lỗi CSV để kiểm thử Validator
├── src/
│   ├── __init__.py
│   ├── models.py                          # Cấu trúc Process (PCB), GanttSegment, StepSnapshot, ScheduleResult
│   └── csv_io.py                          # Đọc/ghi CSV, kiểm tra & xử lý dữ liệu sai + CLI demo
├── tests/
│   └── test_csv_and_model.py              # Bộ 5 unit tests cho Process, tie-breaking & CSV I/O
└── docs/
    ├── ke-hoach-8-tuan.md                 # Kế hoạch 8 tuần & quy ước nhánh Git
    ├── theo-doi-tien-do.md                # Bảng Kanban theo dõi tiến độ & mẫu biên bản họp
    ├── mo-hinh-va-du-lieu.md              # Đặc tả Input/Output, giả định & tie-breaking
    ├── so-do-mo-hinh.drawio               # Sơ đồ mô hình hệ thống (mở trên app.diagrams.net)
    └── Bao_Cao_Thanh_Vien_1_OS_SCH_03.docx  # Báo cáo Word phần Thành viên 1
```

## 3. Hướng dẫn chạy kiểm thử nhanh (Python 3.10+, không cần cài thư viện ngoài)

```bash
git clone https://github.com/Nhan22032006/group3.git
cd group3

# 1. Kiểm thử đọc CSV chuẩn (Dataset A)
python src/csv_io.py data/sample_normal.csv

# 2. Kiểm thử đọc & lọc 5 dạng dữ liệu CSV sai
python src/csv_io.py data/sample_invalid.csv

# 3. Chạy toàn bộ unit test của Thành viên 1 (5/5 PASS)
python -m unittest tests/test_csv_and_model.py -v
```
