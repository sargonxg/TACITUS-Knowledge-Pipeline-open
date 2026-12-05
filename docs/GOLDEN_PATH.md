# Golden path · Syria negotiation → Workbench policy import

Concrete, inspectable path from this repository’s reference pipeline into [tacitus-workbench](https://github.com/sargonxg/tacitus-workbench) Policy briefing mode. Only commands actually run for this write-up are listed, with their receipts.

This path uses a historical UN Security Council resolution 2254 (2015) fixture. It is not a current Syria assessment. Replay imports committed provider recordings; it does not authenticate transport or make a fresh model call.

## 0) One-shot script

From the repository root:

```sh
cd reference-pipeline
bash scripts/golden_path_syria.sh
```

The script builds the Syria context (`model_calls: 0`), replays the two committed agent recordings, prints receipts, and lists the files an engineer should open next — including Workbench `workflow-result.json` import.

## 1) Build the Syria negotiation context

```sh
cd reference-pipeline
PYTHONPATH=src python3 -m tacitus_pipeline build \
  --input examples/syria-negotiation/collection.json \
  --ontology ontology/negotiation.json \
  --layer layers/syria-negotiation.json \
  --question "Prepare a negotiation-policy desk note: who was asked to do what in resolution 2254, which historical timetables and conditions matter, and what cannot be inferred about implementation?" \
  --output build/syria \
  --force
```

Receipt printed by the command (and written to `build/syria/receipt.json`):

```json
{
  "format": "tacitus-reference-receipt/1",
  "context_sha256": "aed0bd3b9192ca09f9a5a91b4affa1d7448d418f4bb71aa6550f16e7a352c287",
  "context_bytes": 6066,
  "budget_bytes": 24000,
  "source_records": 1,
  "selected_statements": 3,
  "omitted_statements": 0,
  "model_calls": 0,
  "model_quality_gain_established": false
}
```

Open next: `build/syria/brief.md`, `build/syria/capsule.json`, `build/syria/receipt.json`.

Owner note: this question matches `examples/syria-negotiation/compiled` and the committed agent recordings. The shorter question string in `reference-pipeline/docs/model-workflows.md` produces a different `context_sha256` and will not bind those recordings.

## 2) Replay the recorded two-step agent (no live provider)

```sh
cd reference-pipeline
rm -rf build/syria-agent
PYTHONPATH=src python3 -m tacitus_pipeline.agent prepare \
  --bundle build/syria \
  --output build/syria-agent/step-0 \
  --force
PYTHONPATH=src python3 -m tacitus_pipeline.agent advance \
  --bundle build/syria \
  --state build/syria-agent/step-0/agent-state.json \
  --recording examples/syria-negotiation/agent-recording-0.json \
  --output build/syria-agent/step-1 \
  --force
PYTHONPATH=src python3 -m tacitus_pipeline.agent advance \
  --bundle build/syria \
  --state build/syria-agent/step-1/agent-state.json \
  --recording examples/syria-negotiation/agent-recording-1.json \
  --output build/syria-agent/step-2 \
  --force
```

Status lines from this run: `model_steps` 0 → 1 → `draft_for_human_review` with `model_steps` 2.

Trimmed `build/syria-agent/step-2/workflow-result.json` run receipt:

```json
{
  "format": "tacitus-policy-workflow/1",
  "review_state": "draft_for_human_review",
  "model_calls": 2,
  "provider": "cloudflare",
  "model_requested": "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
  "context_sha256": "aed0bd3b9192ca09f9a5a91b4affa1d7448d418f4bb71aa6550f16e7a352c287",
  "usage": {
    "completion_tokens": 372,
    "prompt_tokens": 2055,
    "total_tokens": 2427
  }
}
```

Byte check from this run: `build/syria-agent/step-2/workflow-result.json` is identical to `examples/syria-negotiation/agent-step-2/workflow-result.json`.

Open next: `build/syria-agent/step-2/workflow-result.json`, `build/syria-agent/step-2/draft.md`.

## 3) Import into Workbench Policy briefing

In [tacitus-workbench](https://github.com/sargonxg/tacitus-workbench):

```sh
cd apps/workbench
npm ci --ignore-scripts --registry=https://registry.npmjs.org
npm run typecheck
npm run build:showcase
npm run preview:showcase
```

Open `http://127.0.0.1:8767/?mode=workflow`. Load the recorded Syria briefing, or import `workflow-result.json` from step 2 (or the committed copy under `examples/syria-negotiation/agent-step-2/`).

Workbench ships the same bytes as `apps/workbench/public/examples/syria-policy-workflow.json` (verified byte-identical to the KP recording in this golden-path run). Select a draft item to read exact quotations beside the claim; expand agent steps and model usage. Full Workbench commands and receipts: that repository’s `docs/GOLDEN_PATH.md`.

## What this path establishes

- Offline build assembles source-linked context with **zero model calls**.
- Recorded agent replay retains **two model steps**, exact citations and qualification flags, ending in `draft_for_human_review`.
- Workbench is a **read-only inspector** of `tacitus-policy-workflow/1`; it does not generate, approve or attach to PRAXIS.

Live Cloudflare/Ollama generation remains documented in `reference-pipeline/docs/model-workflows.md` and is outside this credential-free golden path.
