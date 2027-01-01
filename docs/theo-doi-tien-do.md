# Theo dõi tiến độ nhóm (Progress Tracker — OS_SCH_03)

- **Hình thức cập nhật:** Cuối mỗi tuần (Chủ nhật, họp nhanh 15–20 phút)
- **Người điều phối & cập nhật bảng:** Thành viên 1 — Đổng Thành Nhân

## 1. Bảng trạng thái công việc (Kanban Tracking)

| ID | Hạng mục công việc | Phụ trách | Nhánh Git | Hạn chót | Trạng thái | Ghi chú kiểm duyệt |
|---|---|---|---|---|---|---|
| T01 | Tạo repo, `.gitignore`, `README.md`, kế hoạch 8 tuần | TV1 | `feat/tv1-data-csv` | Tuần 1 | `Done` | Đã chốt quy ước & cấu trúc repo |
| T02 | Cấu trúc `Process`, đọc/ghi CSV, xử lý dữ liệu sai + unit test | TV1 | `feat/tv1-data-csv` | Tuần 2 | `Done` | Đã kiểm thử đủ 5 nhóm lỗi CSV |
| T03 | Sơ đồ mô hình `.drawio`, Input/Output, Giả định, Tie-breaking | TV1 | `feat/tv1-data-csv` | Tuần 2 | `Done` | Có file `so-do-mo-hinh.drawio` |
| T04 | Cài đặt Non-preemptive + xử lý CPU IDLE + trace tay | TV2 | `feat/tv2-non-preemptive` | Tuần 3 | `To Do` | Dùng chung `Process` từ `src/models.py` |
| T05 | Cài đặt Preemptive + ngắt + `remaining_time` + CS + Stress Test | TV3 | `feat/tv3-preemptive` | Tuần 4 | `To Do` | So sánh Tick-by-Tick vs Event-Heap |
| T06 | Kịch bản Starvation + Aging + WT/TAT/RT + Độ phức tạp | TV4 | `feat/tv4-aging-eval` | Tuần 5 | `To Do` | Chạy trên cùng Dataset A & B |
| T07 | GUI + Gantt Chart + hiển thị Ready Queue từng bước + README | TV5 | `feat/tv5-gui` | Tuần 6 | `To Do` | Gộp block liên tiếp cùng PID |
| T08 | Tính tay Expected, test thường/biên/lỗi, Test Report & Bug Log | TV6 | `feat/tv6-tests-report` | Tuần 7 | `To Do` | Báo lỗi trực tiếp qua GitHub Issues |
| T09 | Viết Bìa, Tóm tắt, Mục 1, Mục 6, Q1 & phần kế hoạch Q6 | TV1 | `docs/report-tv1` | Tuần 7 | `Done` | Đã xuất `.docx` đúng mẫu UTH |
| T10 | Ghép báo cáo tổng, làm slide, rà soát trích dẫn & diễn tập | TV6 + Cả nhóm | `main` | Tuần 8 | `In Progress` | Rà soát lần cuối trước ngày nộp |

## 2. Mẫu biên bản họp hàng tuần (Weekly Check-in)
- **Tuần số:** `[1..8]` — **Ngày họp:** `DD/MM/2026`
- **Thành viên tham gia:** `[Danh sách]`
- **Việc đã hoàn thành tuần qua:** `[Link PR / commit]`
- **Vướng mắc / Bug phát sinh:** `[Mã Issue / người xử lý]`
- **Mục tiêu tuần tới:** `[Danh sách task + deadline]`
