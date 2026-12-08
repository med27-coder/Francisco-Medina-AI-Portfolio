# L03 — Storage and Network Throughput

## What I Did

Measured the data path that feeds an AI workload: network transfer times for 1 TB at 1 to 100 Gbps (with 80% link efficiency), local NVMe write and read speeds at three file sizes, and how fast my capstone model file loads from the SSD.

## What I Learned

Units matter: networks are rated in bits and storage in bytes, and the course script's "MB" was really MiB, about 4.9% larger. Storage was far faster than the NPU workload needs, so the bottleneck is not the disk. That led to one design rule for my capstone: keep the model and working images on the local SSD and stage large datasets before timing starts.

**Key results:**

- 1 TB takes 2.78 hours at 1 Gbps and 1.7 minutes at 100 Gbps (80% efficiency)
- SSD reads of 1,314 to 1,593 MiB/s, about 27 times the NPU input demand

## Files

| File | Description |
| --- | --- |
| [`Lab3_Report_Medina.pdf`](./Lab3_Report_Medina.pdf) | Lab report with evidence screenshots |
| [`model_load_test.py`](./model_load_test.py) | My script: times three reads of the model file from the SSD |
