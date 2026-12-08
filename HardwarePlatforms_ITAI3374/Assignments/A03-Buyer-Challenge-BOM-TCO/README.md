# A03 — AI Infrastructure Buyer Challenge: BOM and 3-Year TCO

## What I Did

Priced three ways to run my capstone's edge vision inspector (4 camera stations, 20 images per second): an edge device, a department workstation and a small enterprise server. Built a bill of materials from real listings (observed 16 November 2026) and a three-year total cost of ownership model, traced against six workload requirements.

## What I Learned

The cheapest tier was also the only one whose speed claim rests on my own measurement. Putting every tier on a cost per million inspected images makes them comparable, and swapping the electricity rate changed the TCO by under 3%.

**Key results:**

- Edge tier recommended: $9,655 three-year TCO with tax
- $5.10 per million images, against $14.65 (workstation) and $49.49 (enterprise)
- 4.9 times the needed throughput; the one gap is local retraining

## Files

| File | Description |
| --- | --- |
| [`BOM_TCO_Report_Medina.pdf`](./BOM_TCO_Report_Medina.pdf) | Report with requirements, BOM, TCO and risks |
| [`BOM_TCO_Medina.xlsx`](./BOM_TCO_Medina.xlsx) | Workbook: full BOM, assumptions and TCO formulas |
