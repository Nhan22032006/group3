"""Unit tests cho cấu trúc Process và bộ đọc/ghi/validate CSV (Thành viên 1)."""

import tempfile
import unittest
from pathlib import Path

from src.csv_io import (
    read_processes_csv,
    write_gantt_csv,
    write_processes_csv,
    write_results_csv,
    write_validation_log,
)
from src.models import GanttSegment, Process, ScheduleResult

ROOT = Path(__file__).resolve().parent.parent


class TestProcessModelAndCsvIO(unittest.TestCase):
    def test_tie_breaking_order(self):
        p_a = Process("P4", arrival_time=4, burst_time=5, priority=2)
        p_b = Process("P2", arrival_time=1, burst_time=4, priority=2)
        p_c = Process("P1", arrival_time=1, burst_time=3, priority=2)
        p_d = Process("P3", arrival_time=2, burst_time=2, priority=1)
        ordered = [p.pid for p in sorted([p_a, p_b, p_c, p_d], key=lambda x: x.tie_break_key())]
        self.assertEqual(ordered, ["P3", "P1", "P2", "P4"])

    def test_read_valid_sample_normal(self):
        procs, errs = read_processes_csv(ROOT / "data" / "sample_normal.csv", strict=True)
        self.assertEqual(len(procs), 5)
        self.assertEqual(errs, [])
        self.assertEqual(procs[0].pid, "P1")
        self.assertEqual(procs[4].arrival_time, 18)

    def test_read_invalid_csv_lenient_and_strict(self):
        procs, errs = read_processes_csv(ROOT / "data" / "sample_invalid.csv", strict=False)
        self.assertEqual([p.pid for p in procs], ["P1", "P5"])
        self.assertEqual(len(errs), 5)

        with self.assertRaises(ValueError):
            read_processes_csv(ROOT / "data" / "sample_invalid.csv", strict=True)

    def test_missing_header_and_empty_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad_hdr = Path(tmp) / "bad_hdr.csv"
            bad_hdr.write_text("pid,arrival_time,burst_time\nP1,0,4\n", encoding="utf-8")
            procs, errs = read_processes_csv(bad_hdr)
            self.assertEqual(procs, [])
            self.assertEqual(len(errs), 1)
            self.assertIn("priority", errs[0].reason)

            header_only = Path(tmp) / "empty.csv"
            header_only.write_text("pid,arrival_time,burst_time,priority\n", encoding="utf-8")
            procs2, errs2 = read_processes_csv(header_only)
            self.assertEqual(procs2, [])
            self.assertEqual(len(errs2), 1)

    def test_roundtrip_write_csv_and_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            p1 = Process("P1", 0, 4, 1)
            p1.start_time = 0
            p1.finalize_metrics(completion_time=4)

            p_csv = write_processes_csv(tmp_dir / "in.csv", [p1])
            loaded, errs = read_processes_csv(p_csv, strict=True)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(errs, [])

            res = ScheduleResult(
                mode="non-preemptive",
                processes=[p1],
                gantt=[GanttSegment("P1", 0, 4)],
                steps=[],
                context_switches=0,
                total_time=4,
            )
            r_csv = write_results_csv(tmp_dir / "results.csv", res)
            g_csv = write_gantt_csv(tmp_dir / "gantt.csv", res.gantt)
            l_txt = write_validation_log(tmp_dir / "errors.log", errs)

            self.assertIn("AVERAGE", r_csv.read_text(encoding="utf-8"))
            self.assertIn("P1,0,4,4", g_csv.read_text(encoding="utf-8"))
            self.assertEqual(l_txt.read_text(encoding="utf-8"), "")


if __name__ == "__main__":
    unittest.main()
