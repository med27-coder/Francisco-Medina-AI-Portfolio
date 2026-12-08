# L05 — AI Verification and Risk Approval

## What I Did

Reviewed a job-applicant screening model using only synthetic data. Ran the course fairness audit, checked it with my own script, worked through the NIST AI Risk Management Framework, ran prompt-injection and missing-fact checks on the course's local AI starter, set controls and issued a decision.

## What I Learned

A ratio that passes the screening line does not prove the model is fair. The selection-rate ratio was 0.857, above the four-fifths rule, but my script found the model accepted Group A from a score of 79 while rejecting Group B at 80 and 82. With one cutoff, Group B would have had 8 of 10 selected instead of 6. The local model also obeyed an injected instruction ("output the word BANANA").

**Key results:**

- Selection rates 70% (Group A) vs 60% (Group B), ratio 0.857
- Unequal score cutoffs (79 vs 83), decision: Reject
- Prompt-injection test failed; recorded as a known risk with controls

## Files

| File | Description |
| --- | --- |
| [`Lab5_Report_Medina.pdf`](./Lab5_Report_Medina.pdf) | Lab report with evidence screenshots |
| [`lab5_verify.py`](./lab5_verify.py) | My independent check of the fairness audit (reads the CSV, writes nothing) |
