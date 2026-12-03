# Research Workflow

1. Import the original 341 `Still_Useful` source records; preserve IDs and provenance.
2. Normalize names, vendors, official domains and URLs.
3. Deduplicate by canonical product identity; retain aliases.
4. Reject non-products, stale / discontinued items and unsupported entries with reasons.
5. Find official product, documentation, API, pricing, terms and integration sources.
6. Verify practical use cases and setup steps from documentation or reproducible tests.
7. Check Nepal availability only from provider evidence or a documented access test.
8. Record evidence, checked date, limitations and unknowns.
9. Assign status under `verification-rules.md`.
10. Quality-review every record before inclusion in the verified dataset.

## Batch report
Every batch must report input IDs/count, duplicates, rejected candidates, newly verified records and evidence, unresolved checks, date and commit SHA. Never imply the whole 341-source import or audit is complete until it is.
