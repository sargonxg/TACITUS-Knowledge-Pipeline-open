#!/usr/bin/env bash
# Syria negotiation golden path — credential-free build + recorded agent replay.
# Does not call a live model provider. Live generate/agent run remains optional
# (see docs/model-workflows.md).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

QUESTION='Prepare a negotiation-policy desk note: who was asked to do what in resolution 2254, which historical timetables and conditions matter, and what cannot be inferred about implementation?'

echo "==> 1/3 Build Syria negotiation context (model_calls: 0)"
PYTHONPATH=src python3 -m tacitus_pipeline build \
  --input examples/syria-negotiation/collection.json \
  --ontology ontology/negotiation.json \
  --layer layers/syria-negotiation.json \
  --question "$QUESTION" \
  --output build/syria \
  --force

echo
echo "==> 2/3 Replay committed two-step agent recordings (no live provider)"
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

echo
echo "==> 3/3 Receipts"
PYTHONPATH=src python3 - <<'PY'
import json
from pathlib import Path

receipt = json.loads(Path("build/syria/receipt.json").read_text())
result = json.loads(Path("build/syria-agent/step-2/workflow-result.json").read_text())
committed = Path("examples/syria-negotiation/agent-step-2/workflow-result.json")
print("build receipt:")
print(json.dumps(receipt, indent=2))
print()
print("replayed workflow-result.run:")
print(json.dumps({
    "model_calls": result["run"]["model_calls"],
    "provider": result["run"]["provider"],
    "model_requested": result["run"]["model_requested"],
    "context_sha256": result["run"]["context_sha256"],
    "usage": result["run"]["usage"],
    "review_state": result["artifact"]["review_state"],
}, indent=2))
same = Path("build/syria-agent/step-2/workflow-result.json").read_bytes() == committed.read_bytes()
print()
print(f"replay matches committed agent-step-2/workflow-result.json: {same}")
if not same:
    raise SystemExit("Golden path replay drift: generated workflow differs from the recorded fixture")
if receipt["model_calls"] != 0:
    raise SystemExit("Golden path must not make live model calls")
if result["run"]["model_calls"] != 2:
    raise SystemExit("Unexpected number of recorded steps")
if receipt["context_sha256"] != result["run"]["context_sha256"]:
    raise SystemExit("Replay context does not match the compiled context")
if result["artifact"]["review_state"] != "draft_for_human_review":
    raise SystemExit("Recorded draft must retain its human-review boundary")
PY

cat <<'EOF'

========================================================================
Open these files next (engineer checklist)
========================================================================
  1. build/syria/brief.md
     Evidence worksheet with quotes and reviewer checks.
  2. build/syria/capsule.json
     Bounded context packet (checksum in receipt.json).
  3. build/syria/receipt.json
     Assembly receipt — model_calls must be 0 for the offline build.
  4. build/syria-agent/step-2/workflow-result.json
     Replayed policy workflow result (also committed under
     examples/syria-negotiation/agent-step-2/workflow-result.json).
  5. build/syria-agent/step-2/draft.md
     Cited draft produced after inspect_evidence.

Workbench policy workflow import
------------------------------------------------------------------------
  In tacitus-workbench, build the static viewer and open Policy briefing:

    cd apps/workbench
    npm ci --ignore-scripts --registry=https://registry.npmjs.org
    npm run build:showcase && npm run preview:showcase

  Then open http://127.0.0.1:8767/?mode=workflow

  - Load the recorded Syria example, or
  - Import workflow-result.json from this path
    (build/syria-agent/step-2/ or examples/syria-negotiation/agent-step-2/).

  The Workbench public fixture public/examples/syria-policy-workflow.json
  is byte-identical to the committed KP recording. See:
  ../docs/GOLDEN_PATH.md and the Workbench docs/GOLDEN_PATH.md.
========================================================================
EOF
