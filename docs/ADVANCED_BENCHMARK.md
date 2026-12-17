# Advanced synthetic benchmark

Trainable single-layer softmax intent classifier using bag-of-words features, with deterministic landmark grounding, confidence threshold, explicit ambiguity rejection and BFS path validation. Controlled synthetic paraphrases only; not a pretrained LLM or VLM.

```bash
python -m neural_navigator.learned --seeds 30 --steps 100
python -m unittest discover -s tests -v
```

All rows and seed-level outputs are retained in results/advanced.json and the CI artifact. Summaries are descriptive, not evidence of statistical significance or external validity. The experiment is synthetic; a negative comparison is an informative outcome. No physical deployment, real sensor validation or scientific novelty is asserted.
