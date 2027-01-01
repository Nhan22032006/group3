"""Cấu trúc dữ liệu tiến trình (PCB mô phỏng) và kết quả lập lịch — OS_SCH_03.

Quy ước chung (Data Contract):
- Trạng thái tiến trình: NEW -> READY -> RUNNING -> TERMINATED.
- Độ ưu tiên (priority): số nguyên >= 0, số CÀNG NHỎ -> ưu tiên CÀNG CAO.
- Quy tắc Tie-breaking 3 tầng xác định (deterministic):
    (effective_priority, arrival_time, pid)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional, Tuple


@dataclass
class Process:
    """Mô phỏng khối kiểm soát tiến trình (PCB rút gọn) cho CPU Scheduling."""

    pid: str
    arrival_time: int
    burst_time: int
    priority: int

    # Trạng thái runtime
    state: str = field(default="NEW", init=False)
    remaining_time: int = field(init=False)
    effective_priority: int = field(init=False)
    wait_since_age: int = field(default=0, init=False)
    aged_count: int = field(default=0, init=False)

    # Chỉ số đầu ra
    start_time: Optional[int] = field(default=None, init=False)
    completion_time: Optional[int] = field(default=None, init=False)
    turnaround_time: Optional[int] = field(default=None, init=False)
    waiting_time: Optional[int] = field(default=None, init=False)
    response_time: Optional[int] = field(default=None, init=False)

    def __post_init__(self) -> None:
        self.pid = str(self.pid).strip()
        if not self.pid:
            raise ValueError("PID không được rỗng.")
        if self.arrival_time < 0:
            raise ValueError(f"arrival_time phải >= 0 (nhận {self.arrival_time}).")
        if self.burst_time <= 0:
            raise ValueError(f"burst_time phải > 0 (nhận {self.burst_time}).")
        if self.priority < 0:
            raise ValueError(f"priority phải >= 0 (nhận {self.priority}).")

        self.remaining_time = self.burst_time
        self.effective_priority = self.priority

    def tie_break_key(self) -> Tuple[int, int, str]:
        """Khóa sắp xếp 3 tầng: (effective_priority, arrival_time, pid)."""
        return (self.effective_priority, self.arrival_time, self.pid)

    def finalize_metrics(self, completion_time: int) -> None:
        """Tính các chỉ số TAT, WT, RT khi tiến trình chuyển sang TERMINATED."""
        if self.start_time is None:
            raise RuntimeError(f"Tiến trình {self.pid} chưa có start_time.")
        self.completion_time = completion_time
        self.turnaround_time = self.completion_time - self.arrival_time
        self.waiting_time = self.turnaround_time - self.burst_time
        self.response_time = self.start_time - self.arrival_time
        self.state = "TERMINATED"

    def clone(self) -> "Process":
        """Tạo bản sao sạch để chạy độc lập nhiều biến thể trên cùng bộ dữ liệu."""
        return Process(
            pid=self.pid,
            arrival_time=self.arrival_time,
            burst_time=self.burst_time,
            priority=self.priority,
        )


@dataclass(frozen=True)
class GanttSegment:
    """Một phân đoạn thực thi liên tục trên biểu đồ Gantt (bao gồm cả IDLE)."""

    pid: str
    start: int
    end: int

    @property
    def duration(self) -> int:
        return self.end - self.start


@dataclass(frozen=True)
class StepSnapshot:
    """Ảnh chụp trạng thái Ready Queue và CPU tại một mốc thời gian (dùng cho Trace & GUI)."""

    time: int
    running_pid: str
    ready_queue: Tuple[str, ...]
    event: str


@dataclass(frozen=True)
class ValidationErrorRecord:
    """Ghi nhận chi tiết một dòng dữ liệu sai khi đọc CSV."""

    line_number: int
    raw_pid: str
    reason: str


@dataclass
class ScheduleResult:
    """Gói kết quả chuẩn trả về từ mọi thuật toán lập lịch (tách biệt hoàn toàn khỏi GUI)."""

    mode: str
    processes: List[Process]
    gantt: List[GanttSegment]
    steps: List[StepSnapshot]
    context_switches: int
    total_time: int
    idle_time: int = 0
    aging_threshold: Optional[int] = None

    @property
    def avg_waiting_time(self) -> float:
        if not self.processes:
            return 0.0
        return round(sum(p.waiting_time or 0 for p in self.processes) / len(self.processes), 2)

    @property
    def avg_turnaround_time(self) -> float:
        if not self.processes:
            return 0.0
        return round(sum(p.turnaround_time or 0 for p in self.processes) / len(self.processes), 2)

    @property
    def avg_response_time(self) -> float:
        if not self.processes:
            return 0.0
        return round(sum(p.response_time or 0 for p in self.processes) / len(self.processes), 2)

    @property
    def max_waiting_time(self) -> int:
        if not self.processes:
            return 0
        return max(p.waiting_time or 0 for p in self.processes)

    @property
    def cpu_utilization(self) -> float:
        if self.total_time <= 0:
            return 0.0
        busy = self.total_time - self.idle_time
        return round((busy / self.total_time) * 100.0, 2)

    @property
    def throughput(self) -> float:
        if self.total_time <= 0:
            return 0.0
        return round(len(self.processes) / self.total_time, 4)
