# Empirical Limits of Web Validators for AI-Generated Brazilian Government Pages

Replication artifacts for the LAAI-Ethics 2026 submission.

## Disclaimer

All material in this repository consists of experimental examples produced for academic peer review. The candidate pages reproduce the visual standards of the gov.br portal solely to enable evaluation by web validators (ASES, Lighthouse) and to compare human-authored against language-model-generated outputs under matched constraints. None of the pages is an official publication of the Brazilian Federal Government; the agencies referenced (INSS, IBGE, Ministério do Esporte, CGU) have no connection to this work.

## Contents

- `briefings/` — structured requirements used as input by both human authors (Phase 1) and the language model (Phase 2). One general file with the common normative layers and four page-specific briefings (T1–T4: INSS agency locator, IBGE inflation panel, World Cup informational page, CGU transparency-portal search).
- `pages/phase_1/` — four pages written by senior web specialists under approximately ten hours of dedicated work each (one subdirectory per page: `T1_INSS`, `T2_IBGE`, `T3_WorldCup`, `T4_CGU`). Each subdirectory contains the `index.html`, the gov.br Design System assets, the dataset file referenced by the page, and a viewport screenshot.
- `pages/phase_2/` — four pages generated zero-shot by qwen2.5-coder:14b-instruct from the same briefings (matching subdirectory layout). Each subdirectory additionally contains `meta.json` (runtime metadata), `requisito_processado_fase2.txt` (the prompt sent to the model) and `requisito_processado_fase2.manifest.json` (block-by-block SHA-256 manifest).
- `results/ases/` — eight ASES PDF reports (one per page, in submission order).
- `results/lighthouse/` — eight Lighthouse v13.3.0 JSON reports (one per page).
- `config/runtime.json` — language-model invocation parameters (model identifier, temperature, seed, top-p, context window).
- `scripts/compile_prompt.py` — deterministic prompt compiler. Reads `briefings/general.md` and `briefings/T<N>.md`, writes a single zero-shot prompt and a SHA-256 manifest.

## Phase 1 (human) and Phase 2 (model)

Phase 1 consists of four pages written by senior web specialists from the same briefings under approximately ten hours of dedicated work each. Phase 2 consists of four pages generated zero-shot by qwen2.5-coder:14b-instruct (Apache 2.0) under a local Ollama runtime, with the runtime parameters declared in `config/runtime.json`. Total Phase 2 runtime was 8 minutes and 31 seconds across the four pages on consumer hardware (16 GB of video memory).

## Reproducibility

The prompt compiler is deterministic: identical briefings and identical block order produce identical prompts and identical SHA-256 hashes. Language-model output is not bit-deterministic across hardware and library versions, even at temperature zero; `config/runtime.json` records the parameters used so a third party can reproduce the configuration.

## License

Apache 2.0.
