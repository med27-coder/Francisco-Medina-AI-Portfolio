# A03 — Backpropagation for Kids

**Team 2:** Francisco Medina · Richard Rodriguez · Rida Kashan · Yoana Cook  
**Date:** 02.04.2026

## Problem

Explain backpropagation — one of deep learning's most mathematically dense concepts — to a non-technical audience (younger students / general public) without losing accuracy.

## Approach

6-section presentation built around two core analogies: learning to ride a bike (iterative improvement through mistakes) and baking a salty cake (proportional blame assignment across layers). Deliberately avoided equations; used visual diagrams, comics-style imagery, and a step-by-step forward/backward pass walkthrough.

## Key Concepts Covered

- Forward pass → loss measurement → backward pass → weight adjustment → repeat
- Why backpropagation is more powerful than random trial-and-error: it pinpoints *exactly* which connections caused the error and *by how much*
- Small, stable weight updates (e.g., 0.50 → 0.52 → 0.55 → 0.60) vs. large destructive jumps
- Real-world framing: the same loop that trains a chihuahua/muffin classifier runs inside every modern AI

## Key Findings

The baking analogy was the most effective teaching tool — "sending the blame backward through layers" maps directly to the chain rule without naming it. Audiences at any level can grasp proportional responsibility.

## My Role

I was one of four members of Team 2, with Yoana Cook, Rida Kashan and Richard Rodriguez. The submission does not split the work by person, so instead of claiming specific parts, this lists what the project taught me.

- The training loop: forward pass, measure the error, send it backward through the layers, adjust each weight a little, repeat.
- Backpropagation assigns each connection its share of the error, which is the chain rule without the math.
- Why small, steady weight updates beat large jumps.
- Teaching a dense topic to a non-technical audience without losing accuracy.

## Files

| File | Description |
| --- | --- |
| `A03_team02_franciscomedina_ITAI2376.pdf` | Full 11-slide presentation deck |
