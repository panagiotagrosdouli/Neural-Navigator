# Phase 3 — robustness evaluation

Intent classifier with a conservative grammar envelope, explicit unknown/ambiguous landmark rejection and held-out adversarial synthetic command categories. Compares grammar baseline, learned intent and guarded learned intent. No guarantee for unrestricted natural language.

```bash
python -m neural_navigator.guarded --seeds 30 --steps 100
```

All seeds and all outcomes are kept. Policies share exogenous scenarios; policy-specific decisions may differ. The scenarios and hyperparameters are illustrative, not calibrated; results are descriptive and not evidence of physical performance or novelty. Report negative outcomes and separate in-distribution from external validation.
