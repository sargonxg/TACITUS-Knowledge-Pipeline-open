# 10 minutes: from documents to a bounded context packet

This tour uses only commands run and verified locally in this repository.

## 1) Build one bounded context packet

From the repository root:

```sh
cd reference-pipeline
PYTHONPATH=src python3 -m tacitus_pipeline build \
  --input examples/assessment/collection.json \
  --ontology ontology/policy.json \
  --layer layers/assessment-evidence.json \
  --question "Map assessment evidence and review roles." \
  --output build/assessment
```

Trimmed output:

```json
{
  "format": "tacitus-reference-receipt/1",
  "context_sha256": "886dcd894c6885058e06b7899f5b980066e89ffef29b90902e03c903504eec38",
  "context_bytes": 5225,
  "source_records": 2,
  "selected_statements": 3,
  "model_calls": 0
}
```

## 2) Validate and inspect

```sh
cd reference-pipeline
PYTHONPATH=src python3 -m tacitus_pipeline validate \
  --input examples/assessment/collection.json \
  --ontology ontology/policy.json
```

Trimmed output:

```json
{
  "valid": true,
  "sources": 2,
  "entities": 5,
  "statements": 3,
  "model_calls": 0
}
```

Open:

- `reference-pipeline/build/assessment/capsule.json`
- `reference-pipeline/build/assessment/brief.md`
- `reference-pipeline/build/assessment/receipt.json`

These outputs are deterministic for the pinned fixture and budget. `PYTHONPATH=src python3 -m tacitus_pipeline --help` prints the same verified build, validate and diff examples.

## 3) Run verification checks

```sh
cd reference-pipeline
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 benchmarks/run.py
```

Unit tests: **57** passed locally in this audit run.

Trimmed benchmark output:

```json
{
  "format": "tacitus-assembly-benchmark/1",
  "model_calls": 0,
  "results": [
    {"budget_bytes": 2000, "status": "refused"},
    {"budget_bytes": 4500, "status": "prepared"},
    {"budget_bytes": 5500, "status": "prepared"}
  ]
}
```

## 4) Optional: verify the research releases

From the repository root:

```sh
python3 research/context-capsules/v1/verify.py
python3 research/context-capsules/v1.1/verify.py
python3 research/wind-tunnel-methodology/v1/verify.py
python3 research/wind-tunnel-methodology/v1.1/verify.py
python3 research/ai-governance-source-map/v1/verify.py
python3 research/ai-governance-source-map/v2/verify.py
```

All six commands passed locally in this audit run after refreshing the context-capsule `referenceInputs` hash for `src/tacitus_pipeline/core.py`.
