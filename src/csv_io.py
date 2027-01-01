"""Đọc/ghi CSV và kiểm tra, xử lý dữ liệu sai cho đề tài OS_SCH_03 (Thành viên 1).

Hỗ trợ hai chế độ nạp dữ liệu:
- strict=False (mặc định): bỏ qua các dòng lỗi, ghi nhận đầy đủ vào danh sách ValidationErrorRecord.
- strict=True: phát sinh ValueError ngay khi gặp bất kỳ dòng lỗi nào.
"""

from __future__ import annotations

import csv
import os
import sys
from pathlib import Path
from typing import List, Sequence, Tuple

# Cho phép chạy trực tiếp `python src/csv_io.py <file.csv>`
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.models import GanttSegment, Process, ScheduleResult, StepSnapshot, ValidationErrorRecord

REQUIRED_COLUMNS = ("pid", "arrival_time", "burst_time", "priority")


def read_processes_csv(
    filepath: str | os.PathLike[str],
    *,
    strict: bool = False,
) -> Tuple[List[Process], List[ValidationErrorRecord]]:
    """Đọc danh sách tiến trình từ tệp CSV (hỗ trợ UTF-8 và UTF-8 BOM).

    Kiểm tra các lỗi:
    1. Tệp không tồn tại / rỗng.
    2. Thiếu cột bắt buộc trong dòng tiêu đề (header).
    3. PID rỗng hoặc trùng lặp.
    4. Thiếu cột trong dòng dữ liệu hoặc sai kiểu số nguyên (arrival_time, burst_time, priority).
    5. Vi phạm miền giá trị (arrival_time < 0, burst_time <= 0, priority < 0).
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Không tìm thấy tệp CSV: {path}")

    valid: List[Process] = []
    errors: List[ValidationErrorRecord] = []
    seen_pids: set[str] = set()

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            err = ValidationErrorRecord(1, "", "Tệp CSV rỗng, không có dòng tiêu đề.")
            if strict:
                raise ValueError(err.reason)
            return [], [err]

        normalized_fields = {name.strip() for name in reader.fieldnames if name}
        missing_cols = [c for c in REQUIRED_COLUMNS if c not in normalized_fields]
        if missing_cols:
            msg = f"Thiếu cột bắt buộc: {', '.join(missing_cols)} (cần đủ: {', '.join(REQUIRED_COLUMNS)})."
            err = ValidationErrorRecord(1, "", msg)
            if strict:
                raise ValueError(msg)
            return [], [err]

        for line_no, raw_row in enumerate(reader, start=2):
            row = {k.strip(): (v.strip() if isinstance(v, str) else "") for k, v in raw_row.items() if k is not None}

            # Bỏ qua hoàn toàn dòng trắng
            if all(v == "" for v in row.values()):
                continue

            # Dòng dư cột không có header
            if None in raw_row and raw_row[None]:
                errors.append(ValidationErrorRecord(line_no, row.get("pid", ""), "Dòng có số cột vượt quá header."))
                continue

            pid = row.get("pid", "")
            if not pid:
                errors.append(ValidationErrorRecord(line_no, "", "PID không được rỗng."))
                continue
            if pid in seen_pids:
                errors.append(ValidationErrorRecord(line_no, pid, f"Trùng PID '{pid}'."))
                continue

            try:
                arrival = int(row["arrival_time"])
                burst = int(row["burst_time"])
                priority = int(row["priority"])
            except (KeyError, ValueError):
                errors.append(
                    ValidationErrorRecord(
                        line_no,
                        pid,
                        "Sai kiểu dữ liệu hoặc thiếu giá trị số nguyên ở arrival_time/burst_time/priority.",
                    )
                )
                continue

            try:
                proc = Process(pid=pid, arrival_time=arrival, burst_time=burst, priority=priority)
            except ValueError as exc:
                errors.append(ValidationErrorRecord(line_no, pid, str(exc)))
                continue

            seen_pids.add(pid)
            valid.append(proc)

    if not valid and not errors:
        errors.append(ValidationErrorRecord(2, "", "Tệp CSV chỉ có header, không có tiến trình nào."))

    if strict and errors:
        detail = "; ".join(f"Dòng {e.line_number}: {e.reason}" for e in errors)
        raise ValueError(f"Phát hiện {len(errors)} lỗi dữ liệu CSV: {detail}")

    return valid, errors


def write_processes_csv(filepath: str | os.PathLike[str], processes: Sequence[Process]) -> Path:
    """Ghi danh sách tiến trình đầu vào ra tệp CSV chuẩn."""
    out = Path(filepath)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(REQUIRED_COLUMNS)
        for p in processes:
            writer.writerow([p.pid, p.arrival_time, p.burst_time, p.priority])
    return out


def write_results_csv(filepath: str | os.PathLike[str], result: ScheduleResult) -> Path:
    """Ghi bảng kết quả mô phỏng (ST, CT, WT, TAT, RT + dòng trung bình) ra CSV."""
    out = Path(filepath)
    out.parent.mkdir(parents=True, exist_ok=True)
    headers = [
        "pid",
        "arrival_time",
        "burst_time",
        "priority",
        "start_time",
        "completion_time",
        "waiting_time",
        "turnaround_time",
        "response_time",
    ]
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for p in sorted(result.processes, key=lambda x: x.pid):
            writer.writerow([
                p.pid,
                p.arrival_time,
                p.burst_time,
                p.priority,
                p.start_time,
                p.completion_time,
                p.waiting_time,
                p.turnaround_time,
                p.response_time,
            ])
        writer.writerow([
            "AVERAGE",
            "",
            "",
            "",
            "",
            "",
            result.avg_waiting_time,
            result.avg_turnaround_time,
            result.avg_response_time,
        ])
    return out


def write_gantt_csv(filepath: str | os.PathLike[str], gantt: Sequence[GanttSegment]) -> Path:
    """Ghi chuỗi biểu đồ Gantt ra CSV."""
    out = Path(filepath)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["pid", "start", "end", "duration"])
        for seg in gantt:
            writer.writerow([seg.pid, seg.start, seg.end, seg.duration])
    return out


def write_trace_csv(filepath: str | os.PathLike[str], steps: Sequence[StepSnapshot]) -> Path:
    """Ghi nhật ký truy vết Ready Queue từng bước ra tệp CSV."""
    out = Path(filepath)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time", "running_pid", "ready_queue", "event"])
        for s in steps:
            writer.writerow([s.time, s.running_pid, "; ".join(s.ready_queue), s.event])
    return out


def write_validation_log(filepath: str | os.PathLike[str], errors: Sequence[ValidationErrorRecord]) -> Path:
    """Xuất danh sách lỗi dữ liệu CSV ra tệp log văn bản."""
    out = Path(filepath)
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"Dòng {e.line_number} (PID='{e.raw_pid}'): {e.reason}" for e in errors]
    out.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return out


def _cli() -> int:
    if len(sys.argv) < 2:
        print("Cách dùng: python src/csv_io.py <duong_dan_file.csv> [--strict]")
        return 1
    csv_path = sys.argv[1]
    strict = "--strict" in sys.argv[2:]
    try:
        procs, errs = read_processes_csv(csv_path, strict=strict)
    except (FileNotFoundError, ValueError) as exc:
        print(f"[LOI] {exc}")
        return 2

    print(f"=== KẾT QUẢ ĐỌC CSV: {csv_path} ===")
    print(f"- Số tiến trình hợp lệ: {len(procs)}")
    for p in procs:
        print(f"  + {p.pid}: AT={p.arrival_time}, BT={p.burst_time}, Pri={p.priority}, tie_key={p.tie_break_key()}")
    print(f"- Số dòng dữ liệu lỗi: {len(errs)}")
    for e in errs:
        print(f"  ! Dòng {e.line_number} (PID='{e.raw_pid}'): {e.reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
