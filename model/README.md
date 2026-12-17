# Q+ Working Model v1.0

By Shannon M. Gill, 18 December 2026. A complete mathematical working model of Q+, built around the coined quantum walk as its dynamics.

Start with `RESULTS.md` — structured as (1) the problems, (2) the answers numbered to match, (3) what works, with executed evidence. Detail sits behind those lists in `MODEL-SPEC.md`; the gap-by-gap record is `GAP-CLOSURE.md`.

- `qplus_model.py` — the engine (stdlib + NumPy): geometry, residue sectors, doubling and sector-coupling operators, prime coupling, walk + classical null, equilibrium dynamics, entropy, layers.
- `experiments.py` — theorems, predictions and null-model comparisons; writes `results.json`.
- `test_model.py` — 58 tests.

Run:

```
python3 -m unittest test_model -v
python3 experiments.py
```

Where the source material left a symbol undefined, the model adopts one definition and marks it MODEL ASSUMPTION. Adopted definitions are the model's; the original material is preserved in the workstream directories of this repository and remains distinguishable from the model.
