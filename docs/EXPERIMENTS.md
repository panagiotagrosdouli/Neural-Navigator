# Experimental protocol

## Hypothesis
Conservative controlled-language grounding and shortest-path navigation (rule-based baseline, not a neural model).

## Method
Run the CLI with seeds 0 through 29, holding the number of steps fixed at 100. Preserve every run's JSON, including failures. Do not tune on the evaluation seeds. Report per-seed outcomes and uncertainty intervals; distinguish paired comparisons from unpaired ones.

## Outcomes
Exact target grounding, reachable-path success and rejection of ambiguous or unsupported commands.

## Limitations
This is a constructed simulation and not evidence of hardware performance or scientific novelty. Parameters are illustrative rather than calibrated. No measured results are included until the experiment is executed.
