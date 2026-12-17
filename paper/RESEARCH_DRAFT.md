# Guarded language grounding for discrete navigation

**Working manuscript — not submitted; novelty and external validation pending.**

## Abstract
We investigate guarded language grounding for discrete navigation using controlled reproducible synthetic experiments and a ROS 2 Jazzy research adapter. Across 3,000 sampled synthetic cases, learned intent produced 65 false accepts and 216 false rejects; guarded intent produced 0 false accepts and 216 false rejects. The grammar baseline produced 0 false accepts and 408 false rejects. The constructed grammar is not evidence of arbitrary-language generalization. The findings are conditional on the constructed scenario generator and are not hardware evidence.

## Method
Trainable intent classification, supported grammar, explicit ambiguity rejection, and shortest-path validation on a bounded grid. The ROS 2 adapter returns a proposed route without actuation. Compare policies on shared exogenous scenarios; retain all seeds and failure outcomes.

## Results
Across 3,000 sampled synthetic cases, learned intent produced 65 false accepts and 216 false rejects; guarded intent produced 0 false accepts and 216 false rejects. The grammar baseline produced 0 false accepts and 408 false rejects. The constructed grammar is not evidence of arbitrary-language generalization. See [benchmark run](https://github.com/panagiotagrosdouli/Neural-Navigator/actions/runs/50030985408) and [figure](../docs/figures/phase3.svg). 13 unit tests passed in the ROS 2 container and a valid request plus an invalid request were evaluated over DDS in [the integration run](https://github.com/panagiotagrosdouli/Neural-Navigator/actions/runs/50032077387).

## Limitations
Descriptive means do not establish significance or novelty. No calibrated physical dynamics, real robot deployment, or independent dataset performance is claimed. The adapter is research-only JSON transport, not a safety-rated controller.

## External evaluation
Use authorized held-out R2R instructions and scene connectivity. First measure supported-command coverage and abstention; the current controlled-language classifier is not a vision-language navigation agent and cannot execute full R2R instructions. Add visual grounding and route/goal annotation before reporting standard success rate or SPL. Keep buildings and instructions split by the official protocol.

## Data availability
Synthetic scripts and CI artifacts are available in this repository. Proposed external source: [Room-to-Room (R2R)](https://bringmeaspoon.org/); no external data copied or evaluated in this draft.
