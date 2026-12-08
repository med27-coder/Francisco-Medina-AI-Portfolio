"""Lab 3 extra: how fast does the capstone model file come off the SSD?
Reads siglip2_image.onnx (372 MB) three times in 1 MB blocks and reports MB/s.
Read only. Nothing is written or changed."""
import os
import time

MODEL = "siglip2_image.onnx"  # path to the model file
size_mb = os.path.getsize(MODEL) / 1024 / 1024
print(f"Model file: {os.path.basename(MODEL)}  {size_mb:.1f} MB")
for run in range(1, 4):
    t = time.perf_counter()
    with open(MODEL, "rb", buffering=0) as f:
        while f.read(1024 * 1024): pass
    s = time.perf_counter() - t
    print(f"Read {run}: {s:.3f} s = {size_mb / s:.1f} MB/s")
print("Note: reads 2 and 3 are likely served from the OS cache in RAM, not the SSD.")
