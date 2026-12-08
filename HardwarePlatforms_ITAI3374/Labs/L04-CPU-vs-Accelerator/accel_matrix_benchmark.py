#!/usr/bin/env python3
"""Lab 4 companion: the SAME square matrix multiplication as baseline_matrix_benchmark.py,
timed on this laptop's CPU, GPU (Adreno) and NPU (Hexagon) through ONNX Runtime + QNN.

Matches the baseline: same sizes, same seed rule (numpy default_rng(seed + size), standard
normal), 1 untimed warm-up, then N timed runs, median reported, GFLOP/s = 2*n^3 / s.
Differences, stated on purpose: the GPU/NPU need float32 inputs (the NPU computes in fp16),
so the baseline's float64 matrices are cast to float32. Timing includes copying the two
input matrices to the device and the result back, as a real application would.
Accuracy check: max relative error against the float64 NumPy answer.
Read only except for the output CSV. No driver or system changes, "burst" not used.

Run with the native ARM64 venv:
  python accel_matrix_benchmark.py --sizes 512,1024,1536 --repeats 5 --out lab4_accel.csv
"""
import argparse
import csv
import os
import platform
import statistics
import sys
import time
from datetime import UTC, datetime

import numpy as np
import onnxruntime as ort  # pyright: ignore[reportMissingImports]  (ARM64 Windows build only)
import onnxruntime_qnn as qnn  # pyright: ignore[reportMissingImports]

HERE = os.path.dirname(os.path.abspath(__file__))

REGISTERED = False
def open_session(model, dev):
    """Build ONE session. Each device is built, timed and closed on its own so idle
    ONNX Runtime worker threads (which spin after a run) never steal CPU from another test."""
    global REGISTERED
    if not REGISTERED:
        ort.register_execution_provider_library(qnn.get_ep_name(), qnn.get_library_path()); REGISTERED = True
    so = ort.SessionOptions()
    so.add_session_config_entry("session.intra_op.allow_spinning", "0")
    if dev == "cpu_onnx_fp32":
        return ort.InferenceSession(model, sess_options=so, providers=["CPUExecutionProvider"])
    kind = ort.OrtHardwareDeviceType.GPU if dev.startswith("gpu") else ort.OrtHardwareDeviceType.NPU
    so.add_session_config_entry("session.disable_cpu_ep_fallback", "1")
    devs = [d for d in ort.get_ep_devices() if d.ep_name == "QNNExecutionProvider" and d.device.type == kind]
    if not devs:
        raise RuntimeError("device not found")
    opts = {"htp_performance_mode": "balanced", "enable_htp_fp16_precision": "1"} if kind == ort.OrtHardwareDeviceType.NPU else {}
    so.add_provider_for_devices(devs, opts)
    return ort.InferenceSession(model, sess_options=so)

def timed(fn, repeats):
    r = fn()  # warm-up, untimed
    t = []
    for _ in range(repeats):
        s = time.perf_counter(); r = fn(); t.append(time.perf_counter() - s)
    return t, r

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sizes", default="512,1024,1536"); p.add_argument("--repeats", type=int, default=5)
    p.add_argument("--seed", type=int, default=12345); p.add_argument("--out", default="lab4_accel.csv")
    a = p.parse_args()
    rows = []
    for n in [int(x) for x in a.sizes.split(",")]:
        print(f"Size {n}x{n}: {a.repeats} timed runs + 1 warm-up per device", flush=True)
        rng = np.random.default_rng(a.seed + n)
        L = rng.standard_normal((n, n), dtype=np.float64); R = rng.standard_normal((n, n), dtype=np.float64)
        ref = L @ R
        L32, R32 = L.astype(np.float32), R.astype(np.float32)
        model = os.path.join(HERE, "models", f"matmul_{n}.onnx")
        for name in ("cpu_numpy_fp64", "cpu_numpy_fp32", "cpu_onnx_fp32", "gpu_adreno_fp32", "npu_hexagon_fp16"):
            s = None
            if name == "cpu_numpy_fp64": fn = lambda L=L, R=R: L @ R
            elif name == "cpu_numpy_fp32": fn = lambda L32=L32, R32=R32: L32 @ R32
            else:
                try:
                    s = open_session(model, name)
                except Exception as e:  # noqa: BLE001  any failure to open a device means that device is skipped
                    print(f"  {name}: skipped ({type(e).__name__}: {str(e)[:120]})"); continue
                fn = lambda s=s, L32=L32, R32=R32: s.run(None, {"A": L32, "B": R32})[0]
            t, r = timed(fn, a.repeats)
            err = float(np.max(np.abs(r.astype(np.float64) - ref)) / np.max(np.abs(ref)))
            med = statistics.median(t)
            row = {"size": n, "device": name, "repeats": a.repeats, "warmups": 1,
                   "median_seconds": med, "min_seconds": min(t), "max_seconds": max(t),
                   "median_gflops": 2 * n**3 / med / 1e9, "max_rel_error_vs_fp64": err,
                   "providers": "+".join(s.get_providers()) if s else "numpy",
                   "runs_seconds": ";".join(f"{x:.6f}" for x in t)}
            rows.append(row)
            print(f"  {name:18} median {med:.6f} s  {row['median_gflops']:8.1f} GFLOP/s  error {err:.1e}", flush=True)
            del s
    meta = {"generated_at_utc": datetime.now(UTC).isoformat(timespec="seconds"),
            "python": platform.python_version() + (" ARM64" if "ARM64" in sys.version else " other"),
            "numpy": np.__version__, "onnxruntime": ort.__version__, "platform": platform.platform()}
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]) + list(meta)); w.writeheader()
        for r in rows: w.writerow({**r, **meta})
    print(f"Saved {len(rows)} rows to {a.out}")

if __name__ == "__main__":
    main()
