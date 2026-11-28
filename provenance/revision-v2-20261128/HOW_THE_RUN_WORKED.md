# How the run worked

Run: mr-v2-20261128. Started 2026-11-28 03:58 UTC (04:58 Europe/Berlin). Model: GPT-6 Astra Pro; effort setting not exposed.

The immutable supplied package is extracted separately from the editable edition. Three parallel workers establish a common terminology inventory, a comprehensive per-unit evidence index, and portable XeLaTeX regeneration. After these preparations they review disjoint contiguous ranges; the root editor reviews the first range and integrates records, terminology and output. Complete per-unit records are written atomically. Mechanical checks are not represented as semantic reviews.

Checkpoint target: every 45 minutes from start, numbered without replacement; each contains current deliverables, original scripts and review records, and excludes attached sources and prior ZIPs. Checkpoint timestamps and counts are recorded below; work continues after each save.

Throughput and bottlenecks will be measured from actual completed-unit timestamps at each checkpoint. Initial bottlenecks: bundled and conflicting term decisions; overlapping prior findings; existing build projection assertions tied to exact wording.

Prompt improvements observed so far: distinguish complete editorial coverage from necessarily changing every unit; distinguish inherited source provenance from sources actually opened during this run. These observations do not reduce the required review.

## Checkpoint 01 — 2026-11-28T04:44:02+00:00

Completed 220 of 722 units after 0.75 hours; aggregate 292.6 completed units per elapsed hour. By reviewer: {"root": 65, "terminology": 54, "build": 53, "evidence_index": 48}. The run continues after this checkpoint.

Current bottlenecks: sentence-level scope checking; inflected Marathi terminology; separating retained historical corrections from rejected or superseded findings; generated-reader assertions tied to earlier wording. Recommendation: supply sentence-aligned source/target records and a single canonical build pipeline in future revision packages.

## Allocation update before checkpoint02

Root completed book orders1–120 (including a late-detected unrecorded order27, honestly timestamped when reviewed) and is reviewing661–722. Build completed521–660, then took281–320; it will also take241–280. Terminology owns121–240 plus previously completed117, followed by contextual corpus-wide term harmonization. Evidence reviewer owns321–520. The ranges are disjoint, and each worker follows book order within its range. The additional parallel splits were chosen to finish the whole edition and leave time for source freeze, regeneration and visual QA.

Checkpoint packaging now snapshots each selected file once, then hashes and archives those exact bytes, preventing active edits from making its manifest inconsistent. Historical root mutation scripts are preserved under records/edit_scripts; their unit records are authoritative and those scripts are not idempotent replay tools.

## Checkpoint 02 — 2026-11-28T05:29:10+00:00

Completed 489 of 722 units after 1.50 hours; aggregate 325.1 completed units per elapsed hour. By reviewer: {"terminology": 84, "build": 167, "evidence_index": 98, "root": 140}. The run continues after this checkpoint.

Current bottlenecks: sentence-level scope checking; inflected Marathi terminology; separating retained historical corrections from rejected or superseded findings; generated-reader assertions tied to earlier wording. Recommendation: supply sentence-aligned source/target records and a single canonical build pipeline in future revision packages.

## Checkpoint 03 — 2026-11-28T06:14:34+00:00

Completed 701 of 722 units after 2.26 hours; aggregate 310.1 completed units per elapsed hour. By reviewer: {"terminology": 112, "build": 239, "evidence_index": 140, "root": 210}. The run continues after this checkpoint.

Current bottlenecks: sentence-level scope checking; inflected Marathi terminology; separating retained historical corrections from rejected or superseded findings; generated-reader assertions tied to earlier wording. Recommendation: supply sentence-aligned source/target records and a single canonical build pipeline in future revision packages.

## Checkpoint 04 — 2026-11-28T06:59:03+00:00

Completed 722 of 722 units after 3.00 hours; aggregate 240.5 completed units per elapsed hour. By reviewer: {"terminology": 121, "build": 240, "evidence_index": 140, "root": 221}. The run continues after this checkpoint.

Current bottlenecks: sentence-level scope checking; inflected Marathi terminology; separating retained historical corrections from rejected or superseded findings; generated-reader assertions tied to earlier wording. Recommendation: supply sentence-aligned source/target records and a single canonical build pipeline in future revision packages.
