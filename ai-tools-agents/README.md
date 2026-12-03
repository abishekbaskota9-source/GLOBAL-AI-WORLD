# GLOBAL AI WORLD — AI Tools & Agents Intelligence Database

**Brand:** GLOBAL AI WORLD  
**Tagline:** UNDERSTAND AI. USE AI. BUILD THE FUTURE.

A practical, evidence-backed catalogue of AI tools, agent platforms, frameworks and automation systems that people can actually use.

## Mission
Turn the 341 previously identified `Still_Useful` source records into a deduplicated, tested and documented database. This is part of GLOBAL AI WORLD's AI intelligence and education work—not a generic link directory.

## Research scope
- AI assistants and productivity tools
- AI agents and multi-agent platforms
- Agent frameworks and SDKs
- Workflow automation and business operations
- Research, coding, browser and computer-use agents
- RAG, knowledge systems, memory and MCP integrations
- Image, video, audio and voice production tools
- APIs, model platforms and deployment infrastructure

## Evidence standard
1. Official product page and official documentation are primary.
2. Check API references, pricing, plan limits, terms, release notes and integration docs.
3. Nepal availability must be evidenced; otherwise record `unknown`.
4. Distinguish native integrations, API, webhooks, MCP, SDK and community connectors.
5. Verify practical setup and use case; marketing claims alone are insufficient.
6. Never label a feature or record Verified without supporting evidence.
7. Deduplicate by canonical product identity and official domain; preserve aliases and provenance.

## Starting point
- Source set: 341 records previously marked `Still_Useful`.
- Import status: **not yet imported**; these are source records, not 341 verified tools.
- Initial candidates: n8n, CrewAI, OpenAI Agents SDK, Dify, LangGraph and Relevance AI. These remain candidates until individually researched.

## Status lifecycle
`candidate` → `pending` → `partially verified` → `verified`

Also use `discontinued`, `not a usable product` or `duplicate` where evidence supports those outcomes.

## Data
- `data/tools.csv`: canonical AI tool and agent records.
- `data/source_queue.csv`: source intake queue and provenance.
- `schemas/tool.schema.json`: record schema.
- `docs/verification-rules.md`: evidence and status rules.
- `docs/research-workflow.md`: repeatable audit workflow.
- `CHANGELOG.md`: auditable project changes.

Project scaffold created 2026-12-03. This date does not verify individual vendor claims; each record has its own verification date.

## Source intake import — 2026-12-03

The 341 records classified as `STILL USEFUL` in `Video_Tools_Agents_Practical_Audit_v2.xlsx` have been imported into five CSV batches under `data/source-intake/`.

| Batch | Records |
|---|---:|
| [source-queue-001.csv](data/source-intake/source-queue-001.csv) | 69 |
| [source-queue-002.csv](data/source-intake/source-queue-002.csv) | 69 |
| [source-queue-003.csv](data/source-intake/source-queue-003.csv) | 69 |
| [source-queue-004.csv](data/source-intake/source-queue-004.csv) | 69 |
| [source-queue-005.csv](data/source-intake/source-queue-005.csv) | 65 |
| **Total** | **341** |

The batch files preserve source IDs, original source indexes, detected tool names, categories, original source URLs and source dates. The original workbook's practical assessment for every source is preserved in [source-assessments-001.csv](data/source-intake/source-assessments-001.csv) and [source-assessments-002.csv](data/source-intake/source-assessments-002.csv). All 341 entries remain `NOT_VERIFIED`; these are source leads, not confirmed products. Exact source-ID and original-URL uniqueness checks passed.

See the [source import and initial candidate audit report](reports/source-import-and-initial-audit-2026-12-03.md).

## Initial candidate catalogue

Six preliminary product/framework records are now in `data/tools.csv`: n8n, CrewAI, OpenAI Agents SDK, Dify, LangGraph and Relevance AI. All are marked `partially verified`. Nepal availability remains unknown for five; OpenAI's API supported-country list includes Nepal. No live account, billing or hands-on workflow tests have been claimed.

## Current status

- Source intake: 341/341 imported and structurally checked.
- Product verification: 6 preliminary records, all partially verified.
- Product-level deduplication: pending.
- Full 341-source content review: pending.
- Nepal account/payment testing: pending.
- Hands-on integrations and tutorials: pending.

## Automated validation

- Validator: [\`scripts/validate_catalogue.py\`](scripts/validate_catalogue.py)
- GitHub Actions workflow: [\`validate-ai-tools-catalogue.yml\`](../.github/workflows/validate-ai-tools-catalogue.yml)
- The validator checks batch row counts, unique source IDs and URLs, source status, assessment-map coverage/distribution, catalogue enums and JSON-array fields.
- A local connector-side structural check passed for 341 source records, 341 assessment mappings and six catalogue records. GitHub Actions execution has not yet been confirmed.
