---
name: autoresearch
key: autoresearch-nanochat
description: >-
  Run autonomous single-GPU LLM training experiments based on
  karpathy/autoresearch. Use when asked to improve a nanochat-style model by
  iterating on train.py: edit the training file, run one fixed 5-minute
  experiment, compare val_bpb (lower is better), then keep or revert the change,
  and repeat. Do NOT use for general code review or non-training tasks.
metadata:
  source: https://github.com/karpathy/autoresearch
  trust_level: scripts_executables
  license: MIT
---

# autoresearch

Autonomous overnight research loop on a single-GPU nanochat training setup.
You iterate on a single file (`train.py`) to lower validation bits-per-byte
(`val_bpb`). The canonical per-agent instructions live in `program.md` at the
repo root — read it first; this skill is the operational wrapper around it.

## 0. Preconditions
- A single NVIDIA GPU is available (`nvidia-smi` succeeds).
- `uv` is installed. If not: `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Working directory is a clone of the autoresearch repo (or a tuned fork).

## 1. One-time setup
Run only if `.venv` / prepared data are missing:Record the baseline `val_bpb` as the current best.

## 2. Experiment loop (repeat until time/iteration budget is hit)
1. Read `program.md` and the current `train.py`.
2. Form ONE hypothesis (architecture, optimizer, hyperparameter, batch, etc.).
3. Edit ONLY `train.py` to implement it. Keep the diff small and reviewable.
4. Run exactly one experiment: `uv run train.py`
   - Training budget is a fixed 5-minute wall clock; do not change the budget.
5. Parse the final `val_bpb` from the run output.
6. Decision:
   - If `val_bpb` < current best → KEEP. Update best, log the winning diff.
   - Else → REVERT `train.py` to the previous best version.
7. Append a one-line entry to the experiment log: hypothesis, val_bpb, kept/reverted.
8. Go to step 1.

## 3. Hard rules
- Never modify `prepare.py`. Only `train.py` is editable.
- One change per experiment so results stay attributable.
- `val_bpb` is the ONLY success metric. Lower is better; it is vocab-size
  independent, so architectural changes are fair to compare.
- Always keep a recoverable copy of the current best `train.py` before editing.
- Stop and report a summary log when the budget is exhausted.

## 4. Small-GPU notes (e.g. RTX 3060, 12 GB)
The default config targets an H100. On smaller cards, before the loop:
- Use a lower-entropy dataset (e.g. TinyStories) for usable results.
- Lower `vocab_size` (8192 → 4096/2048), `MAX_SEQ_LEN`, `EVAL_TOKENS`.
- Lower `DEPTH` (default 8 → 4) and `TOTAL_BATCH_SIZE` (keep powers of 2).
- Prefer `WINDOW_PATTERN = "L"` over banded patterns.
Or start from a Windows/RTX fork rather than the H100 baseline.
