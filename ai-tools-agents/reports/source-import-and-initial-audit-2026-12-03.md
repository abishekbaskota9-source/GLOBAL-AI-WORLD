# GLOBAL AI WORLD — AI Tools & Agents Intelligence
## Source Import and Initial Candidate Audit

**Audit date:** 2026-12-03  
**Project:** GLOBAL AI WORLD  
**Repository:** https://github.com/abishekbaskota9-source/GLOBAL-AI-WORLD/tree/main/ai-tools-agents  
**Brand:** UNDERSTAND AI. USE AI. BUILD THE FUTURE.

## 1. Executive summary

- Located the correct project folder: `ai-tools-agents/` in the GLOBAL AI WORLD repository.
- Imported all 341 records marked `STILL USEFUL` from `Video_Tools_Agents_Practical_Audit_v2.xlsx` into five source-intake CSV batches.
- Preserved each source's original source index, detected tool name, category, Facebook source URL and source date.
- Assigned every imported source record `STILL_USEFUL_IMPORTED` and `NOT_VERIFIED`. Importing a social-media source does not verify the tool or the claims in the post.
- Exact duplicate original video URLs in the 341 imported records: 0.
- Added six initial product/framework records to `data/tools.csv`; all six are `partially verified`, not `verified`.
- Nepal availability is explicitly `unknown` for five candidates. OpenAI API supported-country documentation lists Nepal; this supports API country eligibility only, not every OpenAI product or feature.

## 2. Source workbook audit

Source workbook: `Video_Tools_Agents_Practical_Audit_v2.xlsx`  
Source sheet: `All_842_Reviewed`

| Source classification | Records |
|---|---:|
| Total source records | 842 |
| Still Useful | 341 |
| Maybe Useful | 263 |
| Pending | 185 |
| Not Useful | 53 |

### Imported 341 Still_Useful records

| Initial assessment from workbook | Records |
|---|---:|
| High potential — demonstrated workflow; verify independently | 70 |
| Medium — potentially useful; needs hands-on test | 214 |
| Low/Medium — promotional claim; verify before use | 47 |
| Exclude / risk | 10 |
| **Total imported** | **341** |

| Source type/category | Records |
|---|---:|
| Other / Needs review | 104 |
| Media / Video / Audio | 98 |
| Web / Coding / App building | 60 |
| Education / Learning | 32 |
| Business / Productivity | 16 |
| Automation / Workflow | 14 |
| Research / Data | 9 |
| AI Agent / Agent workflow | 8 |
| **Total** | **341** |

Additional source checks:
- 79 records contain an explicitly identified tool or agent name.
- 262 records do not explicitly identify a tool/agent in the source field.
- 22 records are categorized as AI Agent / Agent workflow or Automation / Workflow.
- 341 unique source IDs and 341 unique original video URLs were found.
- Zero exact duplicate original video URLs were found in this imported subset.
- Product-level deduplication is not complete. Different source posts may still refer to the same canonical product.

### Important source-quality warning

The workbook's `STILL USEFUL` classification is an intake label, not a safety or product-verification result. Ten records in this subset are already marked `Exclude / risk` by the workbook's practical assessment. They remain in the intake archive for traceability but must not be promoted into the recommended/verified catalogue without review. Some records are general websites, non-AI utilities, promotional posts or workflows that need further inspection.

The supplied original links are Facebook URLs. The workbook itself states that the source author is not an authenticated YouTube channel identity and that provisional tool-maker mappings need primary-source checks.

## 3. GitHub import structure

The 341 source records are split into five manageable CSV files:

| File | Imported records |
|---|---:|
| `data/source-intake/source-queue-001.csv` | 69 |
| `data/source-intake/source-queue-002.csv` | 69 |
| `data/source-intake/source-queue-003.csv` | 69 |
| `data/source-intake/source-queue-004.csv` | 69 |
| `data/source-intake/source-queue-005.csv` | 65 |
| **Total** | **341** |

Each row has:
- `source_id` (stable ID derived from the original source index)
- `source_index`
- `detected_tool`
- `tool_type`
- `original_url`
- `source_date`
- `source_status`
- `verification_status`

The `data/source_queue.csv` file is the intake manifest and candidate queue. The original practical assessment for all 341 source IDs is preserved in `data/source-intake/source-assessments-001.csv` (171 rows) and `source-assessments-002.csv` (170 rows). `data/tools.csv` is the canonical product catalogue and contains only named product/framework records.

## 4. Initial candidate research

All six candidates remain `partially verified`. Official product/documentation pages were checked for product identity, core capabilities and selected pricing/API claims. No live account signup, payment test, full workflow execution or end-to-end integration test was performed.

| Candidate | Product type | Pricing evidence | API / integration evidence | Nepal availability | Current status |
|---|---|---|---|---|---|
| n8n | Workflow automation platform | Self-hosted Community edition; Cloud Starter €20/month annual, Pro €50/month annual; Business €667/month annual self-hosted; Enterprise custom | Public REST API; Cloud API on paid plans, self-hosted API on all editions; native nodes, webhooks and MCP | Unknown | Partially verified |
| CrewAI | Python multi-agent framework | MIT open-source framework; commercial AMP/Factory offerings; public list price not confirmed | Python SDK/framework, model-provider integrations, APIs and MCP tool patterns | Unknown | Partially verified |
| OpenAI Agents SDK | Agent development SDK | SDK package free; model/API inference usage billed separately | Python SDK, Responses API, function tools, MCP and hosted OpenAI tools | API supported-country list includes Nepal | Partially verified |
| Dify | LLM app and agent workflow platform | Sandbox free tier; Professional $590/workspace/year; Team $1,590/workspace/year; self-hosted Community option | Application API, plugins and model-provider connections | Unknown | Partially verified |
| LangGraph | Stateful agent orchestration framework | Open-source core; LangSmith Developer $0/seat/month with usage after included trace quota; Plus $39/seat/month plus usage | Python/JS framework; deployed Agent Server/runtime API; LangSmith observability | Unknown | Partially verified |
| Relevance AI | Cloud AI agent/workforce platform | Free tier listed; paid pricing page shows multiple plan presentations, so exact checkout price needs revalidation | Official API key/SDK and custom REST API integration; 2,000+ app integrations claimed on pricing page | Unknown | Partially verified |

### Candidate-specific verification notes

**n8n**
- Official pricing page describes Cloud Starter, Pro, Business and Enterprise tiers.
- Official API documentation says REST API access is available on paid Cloud plans and all self-hosted editions, but not on the free Cloud trial.
- The self-hosted Community edition is governed by the Sustainable Use License. Hosting n8n as a service, white-labelling it or enabling customers to build/configure their own workflows can require a commercial licence. Review the exact use case before offering n8n as a client-facing SaaS.

**CrewAI**
- Official docs describe Crews and Flows as the core multi-agent and event-driven workflow abstractions.
- Official GitHub repository identifies the framework as MIT-licensed.
- Installation docs specify Python >=3.10 and <3.14 in the reviewed version.
- Framework use does not include free model inference; provider API charges still apply.
- Commercial platform pricing was not publicly confirmed in the sources reviewed.

**OpenAI Agents SDK**
- Official quickstart installs the Python package `openai-agents`, requires an OpenAI API key and uses `Agent` and `Runner`.
- SDK orchestration features include tools, handoffs, guardrails and sessions.
- Do not confuse the Agents SDK with the separately documented hosted Agents API.
- OpenAI's API supported-country list includes Nepal. This is not a guarantee that every OpenAI product, payment method or feature is available in Nepal.

**Dify**
- Official pricing page lists Sandbox, Professional and Team plans and separate self-hosted/community options.
- Pricing page lists 200 Sandbox message credits, 5 apps and 50 knowledge documents; credits are consumed according to model usage.
- API reference is published in official Dify documentation.
- Exact Nepal billing/region eligibility remains unconfirmed.

**LangGraph**
- Official docs describe LangGraph as a low-level orchestration framework/runtime for long-running, stateful agents.
- It supports deterministic and LLM-driven nodes, persistence, streaming and human-in-the-loop controls.
- LangGraph core is distinct from LangSmith hosted tracing, evaluation and deployment products; do not describe the core library as a paid hosted service.
- Nepal availability for LangSmith managed services remains unconfirmed.

**Relevance AI**
- Official pricing page lists a Free tier with 200 actions/month and paid tiers.
- Official API integration documentation describes project API keys and SDK/programmatic access.
- The pricing page showed multiple plan presentations during this review. Exact prices must be checked in the current checkout before being quoted.
- Nepal availability remains unconfirmed.

## 5. Verification policy applied

- Official vendor pages, documentation, pricing, API references, terms and vendor-maintained repositories are primary evidence.
- Third-party posts and social videos are leads only.
- A working homepage is not proof of every advertised feature.
- A free web-app plan does not imply a free API.
- Nepal availability is not inferred from global marketing or general website accessibility.
- A feature is not marked `verified` without current supporting evidence.
- Unknown values remain `unknown`; conflicts and missing evidence are documented.
- Product-level deduplication must use canonical product identity and official domain, not just source URL.

## 6. Remaining work

1. Triage all 341 source records; remove non-AI utilities, irrelevant entries and risky/promotional claims from the product-candidate pipeline while preserving the intake archive.
2. Resolve the 262 source records without an explicit tool name by inspecting the original Facebook content where accessible.
3. Normalize aliases and merge product-level duplicates into canonical records.
4. Complete official pricing, API, licence, integration and privacy checks for the six candidates.
5. Test signup, billing availability and actual service access from Nepal where legally and technically possible.
6. Run hands-on setup tests for the most useful tools and record reproducible steps.
7. Add more real products from the 341 source set only after evidence review.
8. Add automated source checking, URL monitoring, schema validation and a repeatable audit report.
9. Build the searchable dashboard only after the catalogue fields and canonical product records are stable.

## 7. Status at this commit

- [x] Correct GLOBAL AI WORLD repository and project folder located.
- [x] 341 Still_Useful source records imported into five CSV batches.
- [x] Original practical-assessment labels mapped back to all 341 source IDs in two assessment files.
- [x] Intake manifest updated.
- [x] Six candidate records added to canonical tools CSV.
- [x] Official-source research started and evidence URLs recorded.
- [x] Verification status kept at Partially Verified; no candidate marked Verified.
- [ ] Product-level duplicate resolution completed.
- [ ] All 341 source records individually audited.
- [ ] Nepal signup/payment testing completed.
- [ ] Hands-on integrations and tutorials completed.
- [ ] Searchable dashboard and automated ingestion deployed.

**Conclusion:** The source intake import is complete. The AI Tools & Agents catalogue is now populated with six evidence-backed preliminary records, but the full 341-source audit, product-level deduplication, Nepal access testing and hands-on verification are still in progress.

## 8. Repository integrity validation

A connector-side validation pass re-fetched the committed GitHub files and checked:
- Five source batches contain 69, 69, 69, 69 and 65 rows respectively (341 total).
- All 341 source IDs are unique.
- All 341 original source URLs are unique and non-empty.
- All 341 imported source rows retain \`STILL_USEFUL_IMPORTED\` and \`NOT_VERIFIED\`.
- Two assessment maps contain 171 and 170 rows (341 total), with unique IDs matching the source intake.
- Assessment distribution matches the original workbook: 70 high-potential, 214 medium, 47 low/medium promotional, 10 exclude/risk.
- \`tools.csv\` contains six records, 30 columns, valid JSON arrays and allowed enum values.
- No preliminary candidate was promoted to \`verified\`.

An executable validator and a GitHub Actions workflow were added. The connector returned no workflow run for the workflow commit, so CI execution is **not confirmed**; the structural checks above were performed directly against the committed files.
