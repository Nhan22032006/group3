# Đặc tả Mô hình, Dữ liệu, Giả định và Tie-breaking (Thành viên 1)

## 1. Sơ đồ mô hình hệ thống
- Tệp sơ đồ gốc (có thể mở và chỉnh sửa trực tiếp trên https://app.diagrams.net/): `docs/so-do-mo-hinh.drawio`.
- Luồng xử lý 5 khối:
  `Input CSV` → `Validator & CSV Loader` (tách nhánh `Log lỗi` nếu dòng sai) → `Ready Queue (arrival_time <= t, tie-break)` → `Scheduler (Non-preemptive / Preemptive + Aging)` → `Output (Gantt Chart, Metrics, CSV kết quả)`.

## 2. Đặc tả Input / Output
### Input (tệp `.csv`, mã hóa UTF-8)
- Header bắt buộc: `pid,arrival_time,burst_time,priority`
- Ràng buộc miền giá trị:
  - `pid`: chuỗi không rỗng, **duy nhất** trong tệp.
  - `arrival_time`: số nguyên `>= 0`.
  - `burst_time`: số nguyên `> 0`.
  - `priority`: số nguyên `>= 0` (quy ước: **số càng nhỏ ưu tiên càng cao**).

### Output
- Bảng kết quả từng tiến trình (ghi ra `results.csv`):
  `pid, arrival_time, burst_time, priority, start_time, completion_time, turnaround_time, waiting_time, response_time`
- Chuỗi biểu đồ Gantt (ghi ra `gantt.csv`): `pid, start, end` (bao gồm các đoạn `IDLE`).
- Chỉ số tổng hợp: `avg_waiting_time`, `avg_turnaround_time`, `avg_response_time`, `context_switches`, `total_time`.

## 3. Các giả định mô phỏng (Assumptions)
1. **CPU đơn nhân (Single-core):** Tại mỗi thời điểm chỉ có tối đa 1 tiến trình thực thi trên CPU.
2. **Thời gian rời rạc nguyên:** Các mốc thời gian và thời lượng đều là số nguyên.
3. **Chi phí chuyển ngữ cảnh bằng 0 trong công thức thời gian:** Không cộng độ trễ phần cứng vào `CT/WT/TAT`, nhưng vẫn đếm chính xác `context_switches`.
4. **Tiến trình thuần CPU-bound:** Không xét ngắt I/O hay trạng thái chờ thiết bị ngoại vi.
5. **CPU nhàn rỗi (`IDLE`):** Nếu `Ready Queue` rỗng và vẫn còn tiến trình chưa đến, ghi đoạn `IDLE` và nhảy đến mốc `arrival_time` gần nhất.

## 4. Quy tắc Tie-breaking (Phân xử đồng ưu tiên)
Khi có nhiều tiến trình sẵn sàng cùng mức ưu tiên, chọn theo khóa sắp xếp tăng dần 3 tầng:
1. `effective_priority` nhỏ nhất (ưu tiên cao nhất).
2. `arrival_time` nhỏ nhất (FCFS — đến trước chạy trước).
3. `pid` nhỏ nhất theo thứ tự từ điển (`P1 < P2 < ...`).

**Quy tắc trưng dụng ở chế độ Preemptive:** Tiến trình mới đến chỉ được phép ngắt tiến trình đang chạy khi `priority_new < priority_running` (**nhỏ hơn hẳn**). Nếu bằng nhau (`==`), tiến trình đang chạy tiếp tục giữ CPU để tránh chuyển ngữ cảnh dư thừa.
