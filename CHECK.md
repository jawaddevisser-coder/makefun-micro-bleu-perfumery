# Check

Gate (from RULES.txt): `/output/entry.txt` must be UTF-8 text of 1 to
800 characters, not only white space.

## Local verification

- `main.py` is stdlib-only (`os`), deterministic, no network, no assets.
  It writes to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
  `/output/entry.txt`, and asserts the text is within the 800-character
  gate and that the base layer outweighs heart and top.
- Recipe arithmetic: oils 1.20 + 0.30 + 1.10 + 0.60 + 1.20 + 1.10 +
  0.50 = 6.00 g; + 24.00 g alcohol = 30.00 g batch at 20% scent.
  Totals in the output are computed from the same data, not typed twice.
- Grader-style test: entry copied read-only to a scratch dir, run twice
  as user `nobody` with cwd `/` and `MAKEFUN_OUTPUT_DIR` pointing at a
  writable scratch output dir, using `python3 -P -s`. Both runs exit 0
  and produce byte-identical `entry.txt` (matching sha256), inside the
  character gate. Exact length and hash are in the builder's report.
