# R2R instruction coverage audit

Audits the existing controlled-language envelope on external R2R validation instructions. Reports whether a prefix is supported and how often the full command can be parsed as a single landmark name; no visual grounding, trajectory execution or success-rate claim. Unknown landmarks are not supplied artificially.

Source: https://github.com/peteanderson80/Matterport3DSimulator/blob/589d091b111333f9e9f9d6cfd021b2eb68435925/tasks/R2R/data/download.sh. Inputs fetched at runtime, hashes retained; no raw dataset redistribution. Run `python -m neural_navigator.external_eval`. The external workflow must pass before any measured result is claimed.
