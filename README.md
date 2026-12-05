# TACITUS Knowledge Pipeline

[Advantage](docs/ADVANTAGE.md) · [Golden path](docs/GOLDEN_PATH.md) · [Tour](docs/TOUR.md)

[![CI](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/actions/workflows/policy-reference.yml/badge.svg)](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/actions/workflows/policy-reference.yml)

<img src="docs/brand/tacitus-guide.v1.webp" width="59" height="88" align="right" alt="The TACITUS guide for reusable source-linked context">

TACITUS experiments with infrastructure for better AI knowledge generation. Build reusable, source-linked context for a team: exact passages, authored interpretations, qualifications and work products, selected into a bounded capsule for a task. The goal is to keep the context a teammate or agent needs when work continues.

[Company](https://tacitus.me/) · [App](https://app.tacitus.me/) · [TACITUS on GitHub](https://github.com/TACITUS-me) · [Giuliocc on Hugging Face](https://huggingface.co/Giuliocc)

**Golden path (Syria → Workbench):** [docs/GOLDEN_PATH.md](docs/GOLDEN_PATH.md) · run `reference-pipeline/scripts/golden_path_syria.sh` · inspect citations in [tacitus-workbench](https://github.com/sargonxg/tacitus-workbench/blob/main/docs/GOLDEN_PATH.md)

### Verified golden-path receipt (no secrets)

From `bash reference-pipeline/scripts/golden_path_syria.sh` (historical UNSCR 2254 fixture, recorded agent replay):

- build receipt: `model_calls: 0`, `context_sha256: aed0bd3b9192ca09f9a5a91b4affa1d7448d418f4bb71aa6550f16e7a352c287`
- then open the exported `workflow-result.json` in Workbench Policy briefing (`?mode=workflow`)

Full command list and bindings: [docs/GOLDEN_PATH.md](docs/GOLDEN_PATH.md).


## Use the pipeline in Conversation

Sign in to TACITUS, ask a question and attach a capsule, artefact or source. Exact versions travel with the request. Open an answer's citations to check its wording, then save the answer and passages together for reuse. [Open TACITUS App](https://app.tacitus.me/) · [Technology and method](https://tacitus.me/structures/#source-map) · [Reference implementation](reference-pipeline/)

The App's DOXA review model flags English claim and passage pairs that deserve a closer look. Reproduce its fit from pinned Hugging Face benchmark inputs and examine the separate conflict-context test. [Training and evaluation](https://github.com/sargonxg/TACITUS_App/tree/main/docs/generation/doxa-review)

GitHub and Hugging Face publish reproducible source releases, models, datasets and their limits. Working tools require sign-in at their product domains: [DOXA](https://doxa.tacitus.me/) and [Wind Tunnel](https://windtunnel.tacitus.me/). The Spaces currently include legacy public research demos. Their entry-point migration to research landing pages linking to the authenticated products is prepared but requires Hugging Face publishing access. [DOXA Lab](https://huggingface.co/spaces/Giuliocc/doxa-lab) · [Wind Tunnel Lab](https://huggingface.co/spaces/Giuliocc/windtunnel-lab)

## Public context dataset

[GitHub builder and offline verifier](research/hub-context-capsules/v1/) · [Hugging Face research profile](https://huggingface.co/Giuliocc) — dataset publication pending

Inspect the same 4,808 source records, 7,427 typed links and seven bounded reading packets shown on the company Technology page. Every quotation remains tied to a source edition and Unicode offsets. The release includes no customer data, model answers or independent expert approvals.

## Current research releases

- **[TACITUS context capsules · v1.1](research/context-capsules/v1.1/README.md)** — [PDF](research/context-capsules/v1.1/tacitus-context-capsules-v1.1.pdf) · [read online](https://tacitus.me/research/context-capsules/paper/v1.1/). A source-backed architecture and controlled evaluation proposal, including a real NIST draft-to-final handover case and 21 references. Confirmatory efficacy studies have not been run.
- **[Wind Tunnel methodology · v1.1](research/wind-tunnel-methodology/v1.1/README.md)** — [PDF](research/wind-tunnel-methodology/v1.1/wind-tunnel-methodology-v1.1.pdf) · [read online](https://tacitus.me/research/wind-tunnel/paper/v1.1/). An experimental research-preparation procedure and a replayable retrospective GSS comparison. On the twelve selected items, the conditioned recipe has no mean advantage over a national model call.
- **[AI governance source atlas · v2](research/ai-governance-source-map/v2/README.md)** — **4,808 source-linked records and 7,427 typed links**, from four adopted EU instruments and three full historical CJEU judgments. Follow real SCHUFA scoring, online-declaration and Meta/competition cases through exact paragraphs, operative outcomes and the conditions a draft must retain. Editorial routes are separate from extracted links. [The immutable v1](research/ai-governance-source-map/v1/README.md) and all its records remain unchanged.

The papers are institutional working research, not independently peer-reviewed. [The research index](research/README.md) separates implemented checks, recorded results and proposed studies. Both original v1.0 papers remain unchanged in their archived directories. The atlas is a source graph of adopted editions and selected historical judgments, not current consolidated legal analysis or a generation-quality benchmark. The English judgments are translations; the reading routes do not establish organisation-specific findings. A task capsule selects a smaller subgraph for the actual question.

## Build and import a context graph

Python 3.11+. The reference path uses the standard library and makes zero model calls.

```sh
git clone https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open.git
cd TACITUS-Knowledge-Pipeline-open/reference-pipeline
PYTHONPATH=src python3 -m tacitus_pipeline build \
  --input examples/team-handoff/collection.json \
  --ontology ontology/team-knowledge.json \
  --layer layers/team-handoff.json \
  --question "What context should travel with a team handoff?" \
  --app-export --output build/team-handoff
```

Open the App Library, select **Saved capsules → Import context graph**, and upload `build/team-handoff/app-bundle.json`. Preview the passages and qualifications before saving the sources, capsule and artefact. Review the proposed graph before activating it. The demonstration discussion is an authored fixture.

## What the implementation does

- Verifies source editions, Unicode quotation spans, ontology domain/range and required qualifications.
- Builds graph JSON, JSON-LD, a bounded context capsule, an evidence worksheet and a checksum receipt.
- Supports explicit selection, BM25 passage matching and graph expansion bounded to two hops. The selection report explains included and omitted records.
- Compares source collections and identifies interpretations affected by changed editions.
- Exports `tacitus-pipeline-import/1` for the App. Native App records have their own versions and review history.
- Writes a complete output directory with rollback if the final directory replacement fails.

The App preview checks exact text and maps Python code-point offsets to UTF-16 offsets. Importing context makes no model call. Google Quick conversations are available in the authenticated App with a one-time $5 AI reservation budget for new accounts, subject to shared capacity. Other tool and model routes retain their own availability checks.

## Connect a local model to the App

The [local companion](local-companion/) pairs an Ollama or LM Studio server with one authenticated App workspace. Choose an installed model in Conversation or Writing; the companion receives a bounded request, calls your configured loopback server and returns a validated result. Pairing and discovery make no inference calls. The companion downloads no model weights, exposes no public inference endpoint and never automatically repeats an uncertain generation attempt. Execution follows the App's workspace and model-specific controls. A connection listing is not a model-quality guarantee, and no cloud model is substituted silently.

Node 24+, with no package dependencies. [Setup, data boundaries and testing limits](local-companion/README.md).

## Verify

```sh
cd reference-pipeline
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 benchmarks/run.py
```

[Golden path](docs/GOLDEN_PATH.md) · [10-minute tour](docs/TOUR.md) · [Format and import guide](reference-pipeline/docs/app-import.md) · [Ontology](reference-pipeline/docs/ontology.md) · [Task layers](reference-pipeline/docs/semantic-layers.md) · [Model evaluation protocol](reference-pipeline/benchmarks/model-evaluation-plan.json)

The assembly measurements concern retained evidence, selection and byte budgets. The earlier model comparison was mixed. A new quality or workflow-efficiency result requires matched model runs and human review.

## Research and earlier experiments

[Research index](research/README.md) maps primary papers to engineering questions. The original notebooks and provider experiments remain available with their separate dependencies. The maintained starting point is `reference-pipeline/`.

Original code is Apache-2.0. Source documents retain their original attribution and terms.

## Recorded provider compatibility check

[Six live synthetic Cloudflare requests and their failures](reference-pipeline/evaluations/2026-11-23-provider-probe) retain exact inputs, final answers, model identities and token usage. All six responses satisfy the requested JSON schema and resolve their citation IDs. Gemma’s flat answer omits a required condition; GLM’s graph-assisted answer strengthens the procedural status. One task is not a quality benchmark or App/Gateway acceptance. No new inference is needed to inspect these records.


## Verify research releases

Python 3.11+ and Node.js 20+ are sufficient to verify the released artifacts, source spans, graph extraction and score replay. No model calls, credentials, package installation or PDF build tools are required for these checks.

```sh
python3 research/context-capsules/v1/verify.py
python3 research/context-capsules/v1.1/verify.py
python3 research/wind-tunnel-methodology/v1/verify.py
python3 research/wind-tunnel-methodology/v1.1/verify.py
python3 research/ai-governance-source-map/v1/verify.py
python3 research/ai-governance-source-map/v2/verify.py
```

[CI](.github/workflows/context-proposal.yml) runs these checks for research changes. The paper manifests preserve publication hashes and source identities. The atlas verifiers rebuild records and links from pinned official sources and check exact text offsets, relation constraints, counts and cross-instrument scope. Version 2 additionally verifies complete judgment paragraph sequences, historical dates and operative outcomes, editorial-route separation, and immutable v1 file/record preservation. Rebuilding typeset PDFs requires the optional toolchain documented with each paper.
