# Test log — Tiny Robot Coffee Buddy Art Jam entry

Run: 2026-12-01 ~10:20 WIB (build session).
Commands, run with separate temp output dirs:

    MAKEFUN_OUTPUT_DIR=/tmp/test-out1 python3 main.py   # run 1 (main.py v1), exit 0
    MAKEFUN_OUTPUT_DIR=/tmp/test-out2 python3 main.py   # run 2 (main.py v2), exit 0
    MAKEFUN_OUTPUT_DIR=/tmp/test-out3 python3 main.py   # run 3 (main.py v2), exit 0
    python3 main.py                                     # run 4 (main.py v2, default /output), exit 0

## Results

- All four runs exited 0.
- SHA-256 of all five files identical:
  `4de0703de7e8900b0def68ca295b23c4ca9d9a70ac53df4facbd34e0ad1ff2e1`
  (entry.png, /tmp/test-out1/entry.png, /tmp/test-out2/entry.png,
  /tmp/test-out3/entry.png, /output/entry.png).
- `cmp` confirms byte-identical output across all runs and against the
  shipped entry.png.
- Gate check inside main.py (v2) also passed on every v2 run: PNG
  signature valid, 880,487 bytes ≤ 1,048,576, dimensions 896×896 ≤
  1024×1024; post-write SHA-256 of the written file matched the embedded
  picture on every run.

## entry.png

- Valid PNG (magic bytes 89 50 4E 47 0D 0A 1A 0A verified).
- Dimensions: 896 × 896.
- File size: 880,487 bytes.
- Content: tiny cream-white robot buddy with a glowing amber antenna
  tip, rosy cheeks and happy closed smiling eyes, sitting on a wooden
  café table hugging an oversized warm coffee cup with both arms, steam
  swirling gently above, coffee beans scattered on the table, warm honey
  and golden afternoon light (resized from the 1600×1600 generation
  with Lanczos; resized image viewed and confirmed intact).

## Candidates

Three 1600×1600 originals in `candidates/` (~1.8–2.1 MB each, all over
the gate before resize):

1. `media-generation-candidate-1-both-hands-cup-0-e286f910-d5e6-45a8-b9d6-3603bdf49097.png`
   (1,792,534 bytes) — cream-and-copper robot holding a cup to its chest
   in golden bokeh; sweet but quiet expression, robot floats in a
   half-empty blurred frame.
2. `media-generation-candidate-2-scarf-mug-0-6cbcbb02-dd67-4ba8-be16-7a3d4c75ad78.png`
   (2,079,318 bytes) — teal robot in a mustard scarf, heart-shaped steam;
   most expressive face, but the teal body cools the palette and the
   frame is busy.
3. `media-generation-candidate-3-sitting-table-0-0ad627b1-3dba-4e37-8257-ef7c8446e558.png`
   (2,018,356 bytes) — WINNER. Cream robot hugging an oversized cup on a
   café table; boldest silhouette, warmest consistent palette, fills the
   frame best. Full reasoning in `JUDGING.md`.

## main.py revisions

- v1: base64-embedded picture, gate verification (PNG signature, 1 MiB
  cap, 1024×1024 cap) before writing, success line printing bytes and
  dimensions.
- v2 (genuine revision, separate write): added post-write SHA-256
  verification of the written file against the embedded picture's hash,
  and the hash printed in the success line; docstring updated to describe
  the post-write check. Never restored from git.
