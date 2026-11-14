# Log

Append-only. Newest entry last. Do not edit or delete an entry.

## 2026-08-31 — Plan approved

The user approved the FEWIA build plan: ten phases, real Bedrock from
day one, frontend after the MVP checkpoint, private GitHub repo with
stacked PRs. The plan lives in `project-plan.md`. Decisions 0001–0003
record the choices.

## 2026-08-31 — Phase 0 complete

Bootstrapped the repo: git + private GitHub repo, `CLAUDE.md`, six
agents in `.claude/agents/`, `docs/DELEGATION.md`, and the seeded
knowledge graph (69 nodes, 9 communities). Details in
[phases/phase-0.md](phases/phase-0.md).

## 2026-08-31 — Graph copied to graphify-hub

Copied `graphify-out/graph.json` to
`~/GitHub/graphify-hub/out/fewia.graph.json`, next to the graphs from
other projects. The local copy stays for `/graphify query`.

## 2026-08-31 — Wiki created

Adopted the llm-wiki pattern (Karpathy gist) to record work and
decisions: `wiki/` with schema, index, this log, four decision pages,
and the Phase 0 record. `CLAUDE.md` now requires agents to maintain it.

## 2026-08-31 — project-plan.md marked Phase 0 complete

Added a status banner and a Phase 0 completion note to
`project-plan.md` so an executor starts at Phase 1. Closes the open
item in [phases/phase-0.md](phases/phase-0.md).

## 2026-08-31 — Phase 1 complete

Shipped the skeleton as four stacked branches: Compose plus `/healthz`,
the six SQLAlchemy models, the first Alembic migration, and the GitHub
Actions workflow. `docker compose up` serves HTTP 200 on `/healthz`,
`alembic upgrade head` builds the six tables of MVP doc §4 on a clean
database, and ruff, mypy, and pytest pass. CI stays unproven until the
user pushes. Details in [phases/phase-1.md](phases/phase-1.md).

## 2026-08-31 — Phase 1 merged to main

Pushed the four Phase 1 branches and opened pull requests #1 to #4. CI
ran for the first time and passed. The stack then merged into itself,
not into `main`: only #1 reached `main`, because each child pull
request kept its parent branch as its base. Pull request #5 corrected
the state and put all four work items on `main` at `82cbd70`. CI passed
again on `main`. A clean rebuild served HTTP 200 on `/healthz`, built
the six tables, and passed 9 tests. The four `feat/phase1-*` branches
are deleted, local and remote. Details in
[phases/phase-1.md](phases/phase-1.md).

## 2026-08-31 — project-plan.md marked Phase 1 complete

Moved the status banner to Phase 2 and added a Phase 1 completion note
to `project-plan.md`, so an executor does not rebuild the skeleton.

## 2026-08-31 — Phase 1 cleanup

Closed the three review findings on the Phase 1 skeleton: uvicorn now
reloads in Compose so the bind mount takes effect, CI push runs only on
`main`, and revision `0002` adds `uq_predictions_run_user_date` on
`predictions`.

## 2026-08-31 — Decision 0005: human-gated agent learning

Recorded how the agents learn: facts in the wiki, behavioral lessons
through dedicated agent-file PRs, mechanical rules as hooks. Added the
retro step to tech-lead, the rule to `CLAUDE.md`, and the layer guide
to `docs/DELEGATION.md`. Decision:
[decisions/0005-human-gated-agent-learning.md](decisions/0005-human-gated-agent-learning.md).

## 2026-08-31 — Decision 0006: Codex writes, Claude verifies

Adopted the writer/verifier split: Claude drives Codex through
`codex exec`, verifies the diff independently, and reports findings
until they close. `AGENTS.md` now binds Codex to the repo rules.
Decision:
[decisions/0006-codex-writes-claude-verifies.md](decisions/0006-codex-writes-claude-verifies.md).

## 2026-08-31 — Phase 2 synthetic data stack

Added versioned records, a seeded generator, a PostgreSQL loader, and a
CLI. With seed 42, 90 days, and end date 2026-06-30, the loader writes
4 users, 360 finance rows, 360 environment rows, and 341 health rows.

## 2026-09-01 — Phase 2 merged to main

Pull requests #10, #11, and #12 put the synthetic data stack on `main`
at `4e47640`. CI passed on each pull request and on `main`. Two runs of
`python -m app.synth --seed 42 --days 90` wrote identical rows, so the
Phase 2 check holds. Codex wrote the code and Claude verified it
through three rounds of findings. Mutation testing found two defects
that ruff, mypy, and the tests all passed: the loader left the `users`
identity sequence behind, and `--end-date` defaulted to `date.today()`.
Merging #11 with `--delete-branch` deleted the base of #12 and closed
it; recovery restored the branch and retargeted #12. Details in
[phases/phase-2.md](phases/phase-2.md).

## 2026-09-01 — Synthetic environment generator coverage

Added aggregate tests for profile-day rows, stable location types,
venue-count variation, and nonnegative integer counts.

## 2026-09-01 — Decision 0007: evidence ID format

Locked the `evidence_id` string before Phase 3 tools use it. A whole
calendar month keeps the `health:user-1:2026-08` shorthand from the MVP
plan. Every other range uses `health:user-1:2026-07-15..2026-08-04`.
`build_evidence_id` in `backend/app/tools/base.py` is the only writer.
Decision: [decisions/0007-evidence-id-format.md](decisions/0007-evidence-id-format.md).

## 2026-09-01 — Compare evidence preserves both periods

Updated `compare_periods` to sort and retain both evidence spans. Each
period summary now cites its health and finance values separately.
Comparison warnings now identify their period and domain.

## 2026-09-01 — Tool contract fixes B

Closed five tool-contract defects on top of the compare evidence fix.
`get_health_context` now returns `average_intensity_minutes`, so the
`null_fields` warning names no field the caller cannot read. The new
`average_sample_counts` field reports how many non-null values stand
behind each nullable average, so a 1-day average no longer looks like a
30-day one. The prediction stub warning uses the new `stub_result`
code. A FastAPI validation 422 now returns the `error` envelope with
the code `validation_error` and keeps the field list under
`error.detail`. `build_compare_evidence_id` in
`backend/app/tools/base.py` replaces the string surgery in
`compare.py`, and one private helper owns the span format. Five
mutations, one per defect, each failed a test. Codex wrote the code and
Claude verified it. Decisions:
[0006](decisions/0006-codex-writes-claude-verifies.md),
[0007](decisions/0007-evidence-id-format.md).

## 2026-09-01 — Phase 3 complete

The Phase 3 pull requests put the deterministic tools and FastAPI endpoints
on `main` at `fb5c3c8`. PostgreSQL 16 verification returned live August 2026
data with the required evidence fields and error envelope. Details in
[phases/phase-3.md](phases/phase-3.md).

## 2026-09-01 — Compare evidence ID direction

Compare evidence IDs now record period A first and period B second. The
ID identifies the comparison direction and matches the signs of the
returned step and spending deltas. Decision:
[0007](decisions/0007-evidence-id-format.md).

## 2026-09-02 — Model run metadata columns

`model_runs` could not hold the output of a Phase 4 training run.
Migration `0003` adds eight columns: `model_version`, `random_seed`,
`sample_size_train`, `sample_size_test`, `feature_list`,
`split_method`, `missing_data_policy`, and `baseline_mae`. MVP section
7 requires a run to disclose each one. The columns sit on `model_runs`
instead of a second `model_run_details` table, because the table is
small and Phase 6 reads the values in one query. `feature_list` uses
`sqlalchemy.JSON`, not `JSONB`, because the test suite runs on SQLite
and the API runs on PostgreSQL. `model_version` is unique and not null;
a later item writes the value and fixes the format. The names differ
from the tech-lead proposal: `random_seed` replaces `seed`, two count
columns replace three, and `missing_data_policy` is new. Later Phase 4
items MUST use the merged names. PostgreSQL 16 verification applied the
migration, returned the table to nine columns on downgrade, and
restored it. Two mutations failed the new tests. PR #32.

## 2026-09-02 — Machine learning foundation

The backend held no ML dependency and no `app/ml/` package. This work
item adds `scikit-learn`, `pandas`, `numpy`, and `joblib` as runtime
dependencies, and `pandas-stubs` to the dev group. `pandas` and `numpy`
are declared directly, because the feature code imports both. A mypy
override covers `sklearn.*` and `joblib.*`, which ship no type
information. `pandas` and `numpy` are typed and get no override. The
`app/ml/` package holds one docstring and no exports. The `.gitignore`
entry `backend/artifacts/` ignored the artifact directory itself, so a
fresh clone gave training no place to write. The entry now ignores the
contents and keeps `backend/artifacts/.gitkeep`. `pandas` resolves to
3.0.5, because no dependency states a floor. PR #33.

## 2026-09-03 — Plaid and Instacart repository update plan

Added a reference plan for the proposed pivot to a budget-aware grocery
planning agent. The plan preserves the existing course sources and requires
Plaid and Instacart access proof before implementation. It defines the target
architecture, data model, security boundary, evaluation, stacked pull-request
order, MVP checkpoint, and legacy cleanup gates. No application code changed.

## 2026-09-05 — Grocery bot development agent roles

Updated the project agent team for Plaid, Instacart, real Bedrock, and Floci.
Added AI, provider, catalog, database, reliability, security, evaluation, and
documentation roles. Preserved `ml-dev` as a compatibility role without health
training. Each role selects `gpt-6-luna` with `xhigh` effort. The shared
project brief records local web chat and sample-price estimates. The team
guide defines file ownership, parallel work, and independent review boundaries.
Agent configuration is complete before application implementation starts.

## 2026-09-05 — Grocery request and Floci foundation

Started the grocery implementation from merged main at `132614c`. Added
strict meal-request contracts and the sample-price notice. Added Floci 2.0.1
with a pinned digest and persistent local storage. The bootstrap creates two
queues, their dead-letter queues, and an evaluation bucket. It rejects remote
endpoints before client creation. Ruff, format checks, strict app mypy, and
188 tests passed. One existing Starlette/httpx warning remains. Live local
checks passed repeated provisioning, queue round trips, S3 readback, and
restart persistence. An in-memory endpoint mutation failed the guard test.
Claude found no correctness defects; its typing and formatting findings were
corrected. Provider credentials are not configured. Worker execution, provider
adapters, budgeting, Bedrock orchestration, and web chat remain future work.

## 2026-09-05 — Durable jobs and outbox schema

Added jobs and job_outbox through migration 0004. The schema enforces request
idempotency scope, valid states, nonnegative attempts, and one outbox row per
job. Ruff, formatting, strict mypy, and 205 tests passed. Claude reviewed the
schema without blocking findings and independently ran the preceding 201-test
snapshot. Isolated PostgreSQL checks passed clean upgrade, upgrade from 0003,
downgrade, and ORM agreement. The downgrade preserved the existing synthetic
user fixture. The running development database was not migrated.

## 2026-09-05 — Atomic job submission

Added create_job to persist a job and outbox record in the caller's transaction.
Scoped request keys reuse identical jobs and reject different canonical JSON.
Savepoints handle concurrent inserts without committing caller state. Ruff,
formatting, strict mypy, and 228 tests passed with isolated PostgreSQL tests
enabled. Claude independently passed 226 tests plus the two opt-in PostgreSQL
checks and found no blocking defects. A memory-only canonicalization mutation
failed the conflict test. Documented READ COMMITTED isolation and the caller's
rollback and payload-sanitization responsibilities. Queue publication and
leased worker execution remain separate slices.

## 2026-09-05 — Outbox publication to Floci SQS

Added a bounded outbox publisher and local-only SQS adapter. PostgreSQL row
locks let parallel publishers select separate entries. Messages contain only
job IDs. Publication markers commit after successful sends; failed entries
remain pending without blocking later entries in the same batch. Root checks
passed 250 tests with isolated PostgreSQL enabled. Claude independently passed
247 tests plus the publisher PostgreSQL check and found no defects. Live Floci
checks published two synthetic jobs, verified their messages and markers, then
published zero on a repeat run. PR 39 carries the earlier submission code to
main because PR 38 merged into its feature base. Worker execution remains next.

## 2026-09-06 — Development writer policy and worktree lease

Added model routing for Grok 4.6 medium, Spark at its CLI default effort, and
Luna xhigh. Explicit models run first; model-only assignments forbid fallback.
Added a worktree lease with an orphan-group check. Policy and lease tests pass.
This is the first local slice of the development supervisor stack. No saved
checkout or native session configuration has been activated.

## 2026-09-06 — Development CLI event classification

Added structured provider-error and tool-lifecycle parsing. Unknown errors
stop. Tool output cannot trigger quota fallback. A successful final turn clears
an earlier recovered error. Grok 4.6 medium completed a no-tool compatibility
call and a read of an isolated synthetic fixture. The latter verified native
tool_call and tool_call_update events. Spark completed a no-tool call with no
reasoning override. Provider quota exhaustion remains simulated evidence.

## 2026-09-06 — Bounded development process supervision

Added bounded process execution and process-group cleanup before handoff.
Silence requests inspection; it does not trigger fallback. Confirmation tokens
apply to one attempt and cannot override known tool activity or permission waits.
Tests cover silence, confirmed stalls, permissions, failed tasks, and stopping a
child before it writes. Workers cannot detach processes under the task contract.

## 2026-09-06 — Development supervisor workflow integration

Added the CLI entry point, role handoff, bounded fallback, and private progress
checkpoints. Updated writer routing and bounded worker-context instructions.
Exploration can propose alternatives; implementation gets targeted integration
context. Graph access is on demand; this worktree has no graph.

All four backend gates passed: ruff clean, 53 formatted files, strict mypy clean
for 30 files, and 247 tests passed with 3 PostgreSQL skips and 1 warning. Supervisor
checks passed: ruff clean, 11 formatted files, strict mypy clean for 6 files, and
24 tests passed. Claude independent review failed with expired OAuth (401).
The private-file Grok probe was rejected by automatic review and did not run;
the isolated synthetic fixture passed. Full evidence and the local stack are in
`docs/DEV_SUPERVISOR_VERIFICATION.md`. Nothing was pushed, merged, or activated
in the saved checkout. No application worker was launched.

## 2026-09-06 — Codex and Grok independent review policy

The user removed Claude Code from active FEWIA development. Decision 0009
supersedes the earlier writer/verifier contract. Current rules, role policies,
and delegation guidance now require a separate Codex or Grok reviewer with
read-only ownership. Historical Claude files and log entries remain intact.

Corrected stale Luna-only spawning, obsolete role ownership examples, and
assumptions about retained CLI session context. Added a tested exact-file
permission library for Grok. All 14 role TOML files parsed. No global settings,
accounts, subscriptions, installations, pushes, or merges changed.

## 2026-09-06 — Reviewed supervisor runtime and scoped Grok writes

A separate Codex reviewer reproduced lifecycle, question-state, permission-path,
and cleanup-order defects. Grok repaired the assigned files through the CLI
supervisor. Exact Write/Edit rules resolved headless file authorization; command
permissions remained active. The permanent --write-file interface completed the
final repair runs. No permission cancellation triggered provider fallback.

Final independent review found no remaining actionable defects in its scope.
It passed 35 tests and proved six regression mutations fail. Coordinator ruff,
formatting, strict mypy, and 35 supervisor tests passed. Backend gates passed:
247 tests passed, 3 PostgreSQL tests skipped, and 1 Starlette warning remained.
Evidence and activation limits are in docs/DEV_SUPERVISOR_VERIFICATION.md.
The local stack is unpublished. Saved-checkout integration remains separate.

## 2026-09-06 — Supervisor integrated into saved checkout

The user authorized local integration. Saved main was clean at 1dec7d4 and
matched freshly fetched origin/main. A fast-forward integrated the reviewed
six-branch stack at 10cf543. Saved-checkout backend gates passed with 247 tests,
3 PostgreSQL skips, and 1 existing warning. Supervisor gates passed with 35 tests.
All 14 role TOMLs parsed, and the supervisor CLI help exposed the expected flags.

The ignored graph remains an older snapshot: 90 of 96 indexed files match;
6 instruction/wiki files changed. Supervisor files and all role TOMLs lack graph
coverage. Current role files and runbooks remain the source for delegation.
Detailed results and graph gaps are in docs/DEV_SUPERVISOR_VERIFICATION.md.
No remote push, deployment, global change, or application worker was performed.
## 2026-09-06 Repair lease atomics, nondecreasing renew, and lease tests (backend reliability assignment).

Added atomic claim, renewal, and completion helpers on
`codex/job-worker-leases`, based on `0fa4852`. The slice adds 140 application
lines. Claims use fresh tokens and bounded attempts. Expired owners cannot
renew or complete reclaimed jobs. Renewal cannot shorten an existing lease.
The caller owns transactions. The runbook records time, ORM refresh, result,
and acknowledgement contracts. Queue consumption remains the next slice.

Grok 4.6 wrote the initial files. Its first run ended with `task_failed`.
Coordinator checks found six Ruff errors, four mypy errors, and three failing
SQLite timestamp assertions. Independent Codex review found lease shortening
and missing PostgreSQL reclaim and rollback evidence. A second Grok run ended
with `task_failed` and no repair. The coordinator explicitly assigned Spark
through the supervisor. No automatic provider fallback occurred.

Spark repaired the source and tests. PostgreSQL exposed a test that attempted
reclaim before the renewed expiry: one failed and 265 passed. Spark corrected
the test to the exact expiry boundary. Writer checks encountered uv cache
permissions and PostgreSQL connectivity restrictions. Coordinator checks ran
with cache and database access. Spark also appended the entry heading outside
its assigned source/test files; the coordinator retained it and supplied this
record. Scoped CLI permissions do not provide an OS write boundary.

Final coordinator commands from `backend/` passed:

- `uv run ruff check app tests`: `All checks passed!`
- `uv run ruff format --check app tests`: `56 files already formatted`
- `uv run mypy --strict app`: `Success: no issues found in 31 source files`
- `uv run pytest`, with `FEWIA_JOB_TEST_DATABASE_URL` set to an isolated
  migrated PostgreSQL 16 container: `266 passed, 1 warning in 1.30s`

The warning is the existing Starlette/httpx deprecation. No tests skipped.
Independent Codex reviewer `/root/lease_review` approved the final working
tree on `0fa4852`. Its targeted lease suite passed 16 tests with one warning.
It verified queued and expired claim races, old-token rejection, and caller
rollback from separate PostgreSQL sessions. Three temporary-copy mutations
failed: shortening renewal, bypassing renewal tokens, and bypassing completion
tokens. Source SHA-256:
`1e0b25a40ba0f885b1f11e0524180489ebdfc2ac7d72f5eab59be225d162d7f0`.

No SQS consumer, provider execution, deployment, push, or merge was performed.

## 2026-09-06 — Local SQS consumer transport

Added typed receive, visibility extension, and acknowledgement operations.
The adapter uses explicit dummy credentials and bounded long polling. It
validates the expected queue path and normalizes known Floci host aliases to
the configured endpoint. Malformed URLs and receipt handles fail with static
errors. This slice adds 150 application lines.

Independent review found alternate-origin acceptance, parser text leakage,
and empty-receipt acceptance in the initial Grok handoff. Luna repaired these
issues after Spark reached its usage limit. Live Floci returned its container
hostname to host clients, so the reviewed normalization contract replaced
strict alias rejection. A final import-order failure was repaired.

Coordinator gates passed: Ruff clean, 58 files formatted, strict mypy clean
for 32 files, and 333 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Independent Codex runtime_design_review passed
67 adapter tests and approved credential and URL handling. Source SHA-256:
f99a4508a14411379c1d7c845147d5fc7614e6addb47cd47598b4d24ce1f5e4b.
A live isolated Floci queue passed receive, visibility hide, redelivery, and
acknowledgement checks. The temporary queue was deleted. No application queue
messages, external providers, deployments, pushes, or merges were performed.

## 2026-09-06 — Expired job recovery

Added a bounded recovery sweep that locks jobs and outbox entries. Safe jobs
return to queued state with pending publication. Exhausted jobs fail. Unsafe
jobs receive recovery_required without automatic replay. Pending, active, and
terminal jobs remain unchanged. The caller supplies a bounded replay classifier.

Coordinator gates passed: Ruff clean, 60 files formatted, strict mypy clean
for 33 files, and 354 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Independent Codex runtime_design_review passed 21
recovery tests and PostgreSQL probes for claim locks, publisher locks, atomic
reset, pending preservation, and a final-attempt crash. Its unique temporary
schema was removed. Source SHA-256:
78882ca15e9b3d8d955983ff38fe2ec4733adebcab44dcaecbe72743c17e621a.
Real provider replay safety remains an explicit classifier responsibility.

## 2026-09-06 — Versioned grocery recipe catalog

Added ten recipes with per-serving integer quantities, package sizes, dietary
facts, and labeled sample prices. Missing prices remain representable. Pantry
metadata does not authorize omission. Recipe base servings are fixed at one.
The slice adds 142 source/data lines. Grok wrote the initial files; Luna repaired
formatting and interface drift after Spark reached its usage limit.

Coordinator gates passed: Ruff clean, 58 files formatted, strict mypy clean
for 32 files, and 288 tests passed with isolated PostgreSQL enabled. One
existing Starlette warning remains. Independent Codex reviewer domain_review
passed 22 catalog tests and found no blocking defect. It checked malformed
records, optional prices, base servings, and catalog completeness.
Source SHA-256: 4909325b925f888ca71c41474ad34955072bdd932ec82ea80a9ede8e509714d8.
No live pricing, inventory, provider call, push, or merge was performed.

## 2026-09-06 — Deterministic grocery budget

Added integer-cent budget calculation with posted net spending, separate
pending spending, New York month boundaries, and explicit temporary caps for
stale snapshots. Independent review reproduced daylight-saving freshness and
future-time defects. The repaired calculation compares UTC instants.

Grok stopped without files; Spark reached its usage limit. Luna implemented
and repaired this 110-line source slice. Coordinator gates passed: Ruff clean,
58 files formatted, strict mypy clean for 32 files, and 296 tests passed with
isolated PostgreSQL enabled. One existing Starlette warning remains.
Independent Codex reviewer domain_review passed 30 budget tests. Removing UTC
normalization in a temporary copy caused both regression tests to fail.
Source SHA-256: 8558ece83d83e1e114fa95d709a3332a0d1293d6856a4f97b2022beb6734b0e4.
No bank access, provider call, push, or merge was performed.

## 2026-09-06 — Bedrock provider boundary

Added LLMProvider and a bounded Converse adapter with an explicit real AWS
endpoint. Floci credentials and endpoints are not substituted. Independent
review reproduced malformed role, content, and stop-reason acceptance. The
writer repaired structural validation and preserved static failure errors.

Coordinator gates passed: Ruff clean, 68 files formatted, strict mypy clean
for 38 files, and 443 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Independent Codex provider_contracts passed 37
mocked provider tests and malformed-message probes. Provider source SHA-256:
11a4443c268dff95140f9aa7f4d4bbc09e960549da5b17f67cbf0b99047c3729.
The combined source slice is 147 lines. Tool names and argument schemas remain
the agent loop's responsibility. No live Bedrock invocation was performed.

## 2026-09-06 — Delivery contracts and envelope validation

Added typed queue and handler contracts with bounded canonical job envelopes.
Duplicate JSON keys and oversized input are rejected. This 57-line layer
precedes the cooperative execution layer. Its direct tests do not import the
consumer. Combined coordinator gates passed: Ruff clean, 61 files formatted,
strict mypy clean for 34 files, and 295 tests passed with isolated PostgreSQL.
One existing Starlette warning remains. Independent Codex runtime_design_review
passed 29 delivery and execution tests. Delivery source SHA-256:
13ec4846f60fa258fbb458857d2d2ae10a5995856e0e2c784bbe28e4751a1edf.

## 2026-09-06 — Cooperative SQS job execution

Added committed claims, duplicate handling, cooperative heartbeats, bounded
retry delay, and committed terminal results before acknowledgement. Independent
review found a nonterminal acknowledgement bug and permissive envelope parsing.
The repairs retain nonterminal messages and reject malformed envelopes. Delivery
validation and execution ship as separate 57-line and 128-line source layers.

Coordinator gates passed 295 tests with isolated PostgreSQL, plus Ruff, formatting,
and strict mypy. Independent Codex runtime_design_review passed 29 targeted tests.
Its real PostgreSQL/Floci probe verified committed claims and results, harmless
terminal redelivery, active duplicate retention, and invalid-message retention.
The unique queue and schema were cleaned up. Execution source SHA-256:
6a78865e2bc82ba06f67960f23a0c8e28f4f261c8edce9214d71c95f0b279a3b.
The final transport hash in this probe was
baaea517c75b4ebe01de9b273b75f3e5505471d573b9460194f289df2c384b0d.
Background heartbeats and real-provider operation intents remain separate work.

## 2026-09-06 — Deterministic meal estimates

Added a planner that aggregates ingredients before package rounding, preserves
servings, validates diet and exclusions before pantry removal, and labels all
sample estimates. Explicit pantry items remain visible. Missing purchase prices
prevent acceptance. Temporary-cap warnings remain visible for stale spending.

Coordinator gates passed: Ruff clean, 62 files formatted, strict mypy clean
for 34 files, and 335 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Independent Codex domain_review passed 17 planner
tests. It found a weak aggregation test; the writer replaced its quantities
with a discriminating case. Per-meal rounding then failed the regression in a
temporary copy. Request and mapping preservation checks also pass.
Source SHA-256: c4860d76bea9ce55cf260e4e633a80f3021005e44d29851031c648112a05e880.
The slice adds 149 application lines. No provider or purchase call was made.

## 2026-09-06 — Model-facing planning tool

Added a typed Bedrock tool schema and deterministic execution boundary. Model
caps can only reduce the server budget. Invalid arguments and catalog conflicts
produce static errors. Evidence IDs use the existing formatter with a content
hash over request, budget, plan, and source.

Coordinator gates passed: Ruff clean, 76 files formatted, strict mypy clean
for 42 files, and 508 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Independent Codex runtime_design_review passed 19
targeted tests and found no blocking issue. Grok corrected one formatting-only
test call afterward. Source SHA-256:
489fcf5b6385f6c8239708f999dbbff7c1bf61a12919999d4d6ef0a0ea637b7f.
This 134-line tool does not call a model or external provider. Content-derived
IDs alone do not prove an immutable storage layer.

## 2026-09-06 — SDK-native planning results

A no-network botocore check found tuple-valued plan fields were invalid Converse
documents. Grok normalized the planner output to JSON-native values. The SDK
parameter test now passes and a tuple mutation fails it. Independent Codex
runtime_design_review approved the fix; evidence hashing retains equivalent JSON.

## 2026-09-06 — Bounded model-message parsing

Added strict assistant message parsing, tool bounds, stop consistency, duplicate
ID checks, atomic seen-ID updates, and reasoning removal. Grok's broad initial
chat assignment reached its 30-turn limit; smaller assignments preserved its
work. Independent Codex runtime_design_review passed 21 parser tests. The parser
is 150 source lines. No live model call was made.

## 2026-09-06 — Deterministic model tool dispatch

Added a 38-line dispatcher for the single approved planning tool. Unsupported
or invalid calls clear the candidate and return static errors. Traces hold only
tool outcomes and evidence IDs. Coordinator gates passed 535 tests with isolated
PostgreSQL, Ruff, formatting, and strict mypy. Independent review passed 46 parser,
planner, dispatcher, and SDK tests. The loop remains a separate draft.

## 2026-09-06 — Public chat context

Added bounded public dialogue history and aggregate planning context. The helper
rejects injected roles and preserves unknown token usage. Independent review
found one SDK test fixture error. Grok repaired it. Ruff, formatting, strict
mypy, and all 574 backend tests passed with PostgreSQL tests enabled.

## 2026-09-07 — Bounded grocery chat loop

Added an eight-turn Bedrock loop with three planner attempts, public history,
static provider errors, and honest token usage. Incomplete responses discard
candidate plans. Grok repaired a provider exception subtype leak found in
independent review. Ruff, formatting, strict mypy, and all 607 backend tests
passed with PostgreSQL enabled. Live Bedrock validation remains pending.

## 2026-09-06 — Grocery job payload adapter

Added a strict typed job payload with declared budget, spending source, and
period agreement. The adapter calls the deterministic budget and planner tools
between cooperative heartbeats. This 67-line layer precedes the worker command.
Combined coordinator gates passed: Ruff clean, 72 files formatted, strict mypy
clean for 39 files, and 454 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Independent Codex runtime_design_review passed 23
handler/CLI tests. Handler source SHA-256:
652dab5c9fe51237bc1245172587abfa6c9a85ea53f164c8e7743e61b0e2f76d.

## 2026-09-06 — Bounded grocery worker command

Added an agent-queue-only command with bounded message count, signal restoration,
and static failure summaries. This source layer is 97 lines. Coordinator gates
passed 454 tests with isolated PostgreSQL, Ruff, formatting, and strict mypy.
Independent Codex runtime_design_review passed 23 targeted tests and an actual
PostgreSQL/Floci pipeline from create_job through publication and CLI execution.
It stored a 1,703-cent fixture estimate, retained the published outbox, and
restored signal handlers. Temporary queue and schema cleanup passed.
CLI source SHA-256: 2f545d2548c25e8df0991ef597e5a3e8c82ad938fdad666eec15165b0d23d3e9.
This proves local fixture processing, not live provider provenance.

## 2026-09-06 — Grocery API request and response models

Added typed fixture API models and canonical caller-field comparison for stable
idempotent requests. This 65-line model layer precedes the router integration.
Combined coordinator gates passed: Ruff clean, 76 files formatted, strict mypy
clean for 41 files, and 485 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Model source SHA-256:
737e9820c06d4faeed223d3cc04af810e51109305115d31e802a87aa1d8ebf64.

## 2026-09-06 — Grocery job HTTP routes

Added fixture configuration, server-selected user job submission, and restricted
job polling. New requests receive actual-time snapshots. Identical caller fields
reuse the original job and snapshot across midnight or month rollover. Changed
requests conflict. Concurrent insert winners use the same comparison.

Independent review reproduced daily-snapshot idempotency and DST freshness bugs;
Grok repaired both, corrected a contradictory notice test, and fixed formatting.
Coordinator gates passed 485 tests with isolated PostgreSQL, Ruff, formatting,
and strict mypy. Independent Codex runtime_design_review passed 21 targeted tests
and PostgreSQL concurrent/midnight retry probes. Router source SHA-256:
a51739e321fac090f4d26faf3b30a55aee8d21f68d33e9496af42f807fb8bee7.
The router plus registration stays below 150 added source lines. This API reports
fixture provenance. It does not claim live Plaid or Bedrock integration.

## 2026-09-06 — Plaid ledger schema

Added provider Items with credential references and normalized USD transaction
rows. Migration 0005 preserves prior tables and rejects downgrade. The source
slice adds 113 lines including Alembic registration. Coordinator applied the
migration to a disposable database. Ruff, required formatting, strict mypy,
and 300 tests passed; one existing Starlette warning remains. A broader format
scan found an unchanged migration 0003 formatting issue; new migration files pass.

Independent Codex provider_contracts verified PostgreSQL uniqueness, composite
identity, orphan rejection, USD restriction, refund reload, and reflection parity.
All synthetic probe rows were rolled back. No access token or raw response is
stored by this schema. Source SHA-256:
dd07e388ba469a1ef43c061900484f26cfcc745c0a1b6881b3ad3f81e6e31d37.
No live Plaid sync, shared development migration, push, or merge was performed.

## 2026-09-06 — Normalized Plaid sync pages

Added strict normalized page records, exact signed cents, dates, pending flags,
removals, and grocery classification. Raw provider fields do not enter the DTO.
Independent review found Decimal underflow could silently convert tiny nonzero
amounts to zero. Coefficient/exponent conversion repaired that defect.

Coordinator gates passed: Ruff clean, 62 files formatted, strict mypy clean
for 34 files, and 339 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Independent Codex provider_contracts passed 39 tests
and 1,509 exact-value probes under hostile Decimal settings. Grok completed a
file-tool-only constant cleanup to meet the 150-line source cap; coordinator
reran all gates, and independent review confirmed equivalent bounds.
Source SHA-256: 3fd11a6b07c0204ef21e8bb0abdddb8ccfc85efc5070a69d525d03f50fae0664.
No HTTP request or live Plaid sync was performed.

## 2026-09-06 — Plaid Sandbox HTTP adapter

Added a fixed Sandbox sync endpoint with exact Decimal decoding, one transport
attempt, bounded request timeouts, and caller-owned versus adapter-owned client
cleanup. httpx is now a runtime dependency. Independent review found injected
redirects could forward credentials, resolver failures could escape, and error
contexts retained originals. Grok repaired those paths with file tools.

Coordinator gates passed: Ruff clean, 64 files formatted, strict mypy clean
for 35 files, and 355 tests passed with isolated PostgreSQL. One existing
Starlette warning remains. Independent Codex provider_contracts passed 16 mocked
HTTP tests and redirect/timeout/error-context probes. No cross-origin request
occurred in the repaired redirect test. Provider source SHA-256:
83a4069abcbe8da2d0e53e3b8099abe67651b0cf0db053448e1912c514194a57.
No live Plaid request was made. Resolver failure is a static ValueError.

## 2026-09-06 — Atomic Plaid Item synchronization

Added bounded page collection under an owned Item lock. Mutation restarts discard
partial pages and reuse the original cursor. Ledger changes, final cursor, and
freshness commit together. Failures and heartbeat loss roll back the transaction.

Coordinator gates passed: Ruff clean, 66 files formatted, strict mypy clean for
36 files, and 368 tests passed with isolated PostgreSQL. One existing Starlette
warning remains. Initial tests failed on a negative fixture user and a stale
metadata inventory. Grok repaired both and scoped the lock probe to its own
backend PID. Independent Codex provider_contracts passed 20 targeted tests and
verified serialization, non-null cursor restart, and final-heartbeat rollback.
Source SHA-256: 64aecdfd51fdfd98d969dbe5c0427e4b4fa32fe3fcd5912312505d0a1047d0d6.
No live Plaid sync was performed.

## 2026-09-06 — Plaid history readiness guard

The HTTP adapter now requires HISTORICAL_UPDATE_COMPLETE before returning a
sync page. Missing, unknown, initial, and not-ready status cannot advance local
freshness. This follows the documented transactions_update_status contract:
https://plaid.com/docs/api/products/transactions/.

Coordinator gates passed: Ruff clean, 66 files formatted, strict mypy clean for
36 files, and 379 tests passed with isolated PostgreSQL. One existing Starlette
warning remains. Grok wrote the guard; the coordinator applied mechanical Ruff
newline normalization to its test. Independent Codex provider_contracts passed
27 targeted tests and readiness probes. Provider source SHA-256:
4358e880ef498dea32cc2fa755c62db9e971676f142d72e9a3509611c9ed3945.
No live Plaid request was made.

## 2026-09-06 — Consistent ledger spending snapshots

Added one-query aggregation of readiness, oldest sync time, posted spending,
and pending spending across owned Items. Left joins retain empty or uninitialized
Items. Exact signed totals and month/category filters are preserved. SQLite
fixtures now store UTC, matching the production sync path.

Coordinator gates passed: Ruff clean, 68 files formatted, strict mypy clean for
37 files, and 410 tests passed with isolated PostgreSQL. One existing Starlette
warning remains. Independent Codex provider_contracts passed 31 targeted tests
and PostgreSQL single-query, large-sum, filtering, and readiness probes.
Source SHA-256: 5485ed555289e98eb75c6df282fc24f3e07ea5c003a683e1a50ac3e3846814cb.
Missing or incomplete Item data does not silently become zero spending.

## 2026-09-06 — Shopping handoff records

Added migration 0006 and the shopping handoff model. Records bind each request
hash to its user and retain dispatch state, attempt tokens, and retry consent.
Independent review found model and migration parity. The isolated PostgreSQL
upgrade passed. Ruff, formatting, strict mypy, and all 428 backend tests passed.
The service still needs to enforce immutable payloads and fenced completion.

## 2026-09-06 — Grocery web shell

Added a responsive React/Vite shell with local fonts, truthful empty states,
and a loopback API proxy. The generated concept guides the complete surface;
its illustrative values will be replaced by actual planner results.

The initial writer could not resolve npm inside its sandbox. Coordinator
installation found incompatible Vite/plugin versions and missing Node type
libraries. Grok repaired both through file-tool-only assignments. npm install
then reported zero vulnerabilities, and the strict TypeScript/Vite build passed.
Independent Codex domain_review found no shell source blocker. Visual and
interactive review remain pending until controls are connected.

Backend gates on this branch passed: Ruff clean, 64 files formatted, strict
mypy clean for 35 files, and 406 tests passed with isolated PostgreSQL. One
existing Starlette warning remains. The shell is 148 source/config lines.
Only explicit source, lock, and design files are staged; generated dist files
are not included. No provider or purchase behavior is claimed by this shell.

## 2026-09-06 — Web API contracts and test tools

Added typed response contracts, primitive guards, and direct guard tests.
The first layer is independently testable. npm 10 hit a resolver crash; a
project-local npm 12 command regenerated the dependency tree without changing
global tools. Strict frontend build and 20 client tests passed. Independent
Codex domain_review passed the seven first-layer tests and the full client suite.
This is a source review, not completed visual or interaction verification.

## 2026-09-06 — Web response validation

Added independent parsers for config, job, budget, and plan responses. Valid
incomplete estimates remain visible. Unsafe or fractional cents and completed
jobs without results are rejected. Direct validation tests do not import HTTP
helpers. Independent review and the full 20-test client suite passed.

## 2026-09-06 — Web API transport

Added same-origin config, submission, and polling calls with cancellation and
static errors. The body-cancellation test waits until JSON reading begins.
Strict frontend build and all 20 client tests passed. No credentials enter the
browser. HTTP source is 111 lines and has independent tests.

## 2026-09-06 — Cancellable grocery job polling

Added idempotent retry keys, bounded polling, whole-attempt timeout, and stale
response suppression. New submissions clear prior job/error state. Independent
review found and returned incomplete-estimate, numeric, stale-state, and timeout
bugs; Grok repaired them. Strict frontend build and 20 tests passed, including
hung requests, body cancellation, key reuse, late response, and unmount cases.
Polling source is 143 lines. Controls and browser verification remain next.

## 2026-09-06 — Exact web money input

Added decimal-string parsing to safe integer cents and USD formatting. Invalid
negative, fractional-cent, and unsafe values are rejected. The 36-line helper
has direct tests. Independent Codex domain_review approved exactness and bounds.
Combined frontend build and 33 tests passed after adding the meal form.

## 2026-09-06 — Explicit meal and pantry controls

Added controlled meal, serving, budget, diet, pantry, and exclusion inputs.
Request construction copies state and validates catalog choices. Pantry flags
require user selection. Independent Codex domain_review passed 13 money/form
tests and approved labels, disabled semantics, and mutation guards. The strict
frontend build and all 33 frontend tests passed. Form source is 150 lines.
App wiring and browser verification remain separate work.

## 2026-09-06 — Server estimate view

Added the estimate view with exact sample costs, package counts, pantry controls,
and source labels. Missing prices remain incomplete. Draft changes retain the
previous server estimate. Independent review passed after the source-label repair.
All 45 frontend tests and the production build passed. Browser checks remain pending.

## 2026-09-06 — Grocery conversation status

Added example actions, job status, and retry controls. Errors suppress stale
conversation status. Independent review passed. All 45 frontend tests and the
production build passed. The app wiring follows in a separate layer.

## 2026-09-07 — Web request state

Connected configuration, meal drafts, submission, retry, and pantry state.
Grok repaired stale-configuration submission after independent review.
Original-body retries preserve ambiguous requests. All 56 frontend tests and
the production build passed. App rendering and browser checks follow.

## 2026-09-07 — Immutable grocery evidence schema

Added migration 0007 and content-addressed evidence records. Grok repaired a
PostgreSQL-only check that broke SQLite setup. Mechanical import sorting fixed
one Ruff error. Ruff, formatting, strict mypy, migration, and all 801 backend
tests passed. Independent PostgreSQL probes accepted a valid row and rejected
invalid hashes, foreign owners, updates, and deletes. Privileged table or trigger
changes remain outside the row-level immutability boundary. Persistence follows.

## 2026-09-07 — Background job lease renewal

Added serialized background and manual heartbeats. Completion waits for thread
shutdown and rejects late lease loss. Grok repaired the strict context-manager
return annotation and strengthened two contention tests after review. Ruff,
formatting, strict mypy, and all 501 backend tests passed.

Independent PostgreSQL checks observed five renewals through distinct sessions.
Seven renewal sessions applied local lock and statement timeouts. A held row
returned SQLSTATE 55P03 after 5.056 seconds. The worker returned lease_lost,
kept the result unset, skipped acknowledgment, and joined the renewal thread.
Connection, pool, and broken-socket timeouts remain a separate runtime concern.

## 2026-09-07 — Instacart development transport

Added one-attempt products-link requests to the fixed development endpoint.
The adapter blocks redirects and validates HTTPS response hosts. Grok repaired
deep JSON handling and encoded control rejection after independent review.
Ruff, formatting, strict mypy, and all 518 backend tests passed. Mocked HTTP
checks do not prove live provider access or a successful shopping handoff.

## 2026-09-07 — Verified evidence inputs

Added evidence normalization from server budget inputs and recomputed plans.
Forged costs, sources, and owner-dependent IDs are rejected. Grok repaired deep
JSON error handling after review. Ruff, formatting, strict mypy, and all 923
backend tests passed on the combined evidence branch.

## 2026-09-07 — Atomic evidence storage

Added full-hash evidence inserts and owner-filtered reads. Identical snapshots
reuse an ID. Conflicts never overwrite records. Grok repaired a SQLAlchemy
statement annotation after strict mypy failed. All four backend gates passed,
including 923 tests. Independent PostgreSQL concurrency tests passed. Migration
trigger probes remain the separate evidence for row immutability.

## 2026-09-07 — Grocery form styles

Added readable form and conversation styles as a foundation for app integration.
The combined UI branch passed 66 tests and its production build. Independent
source review passed. Browser verification follows after the app wiring layer.

## 2026-09-07 — Grocery estimate styles

Added responsive estimate rows, pantry controls, and sample-price states.
The stylesheet stays within its review layer. Independent source review passed.
The combined UI branch passed 66 tests and its build. Browser checks follow.

## 2026-09-07 — Grocery app wiring

Connected the meal form, submission state, server estimates, and retry controls.
Grok repaired enabled controls that did nothing during catalog failures.
The development proxy defaults to the isolated API on loopback port 8010.
Independent review, all 66 frontend tests, and the production build passed.
Browser verification remains pending. The interface does not claim live chat.

## 2026-09-07 — Browser-driven grocery refinements

Added a nearby rebuild action for changed estimates. Fixed the mobile servings
layout, desktop spacing, package wording, duplicate warnings, and favicon request.
Independent source review and all 72 frontend tests passed. The build passed.
Before these refinements, the real browser-to-SQS flow returned 17.03 dollars,
then 11.04 dollars after olive oil entered the pantry. Post-change browser checks
follow. Mobile document width matched its 390-pixel viewport in the baseline.

## 2026-09-07 — Deterministic shopping payload

Added ingredient-only Instacart payloads with canonical hashes. The builder
preserves required quantities and removes only confirmed pantry purchases.
Grok repaired malformed expiry, unit, recursion, and ingredient validation after
independent review. Ruff, formatting, strict mypy, and all 594 backend tests
passed. No live shopping link was created. Durable dispatch follows.

## 2026-09-07 — Database acquisition bounds

Added PostgreSQL connection and pool timeouts with statement and lock limits.
SQLite receives no PostgreSQL-only options. Grok repaired tests that assumed
unsupported URL aliases and an uninstalled driver. Independent review passed.
Ruff, formatting, strict mypy, and all 540 runtime-branch tests passed.

## 2026-09-07 — Continuous grocery worker

Added continuous recovery, outbox publication, and agent-job consumption.
Grok repaired standalone model registration and failure counter retention after
independent review. All 540 backend tests, Ruff, formatting, and strict mypy
passed. Actual continuous Floci execution follows; bounded consumer probes
already passed against the isolated emulator.

## 2026-09-07 — Ordered chat evidence revisions

Added evidence callbacks before tool-success publication. Traces keep ordered
call occurrences even when immutable snapshot IDs repeat. Limits and incomplete
results clear final revision IDs. Grok repaired an empty-string test assertion
after review. All 990 backend tests, Ruff, formatting, and strict mypy passed.
Independent targeted review passed 71 tests. Job adapters follow.

## 2026-09-07 — Recorded plan jobs

Plan jobs now return the validated request and accept an evidence recorder.
The job freezes its calculation time and records before returning a result.
Independent review and all four backend gates passed, including 1,011 tests
on the combined adapter branch.

## 2026-09-07 — Recorded chat jobs

Added typed chat-job input and server-budget calculation. Public history passes
the bounded context validator. Each valid tool result is stored before the next
model turn. Independent review and all 1,011 backend tests passed with the
required lint, format, and type checks. Live model calls remain unverified.

## 2026-09-07 — Agent job routing

Added a handler factory for the single demo user. Plans remain available without
a model. Chat requires a provider; unknown operations fail before execution.
Both paths record evidence. Independent review and all 1,011 backend tests
passed. Worker and HTTP configuration follow.

## 2026-09-07 — Bounded demo startup

Added migration, idempotent demo-user seeding, and local Floci provisioning.
Child commands use bounded timeouts and static status output. Grok repaired
one strict typing issue and a retry-test setup error. Independent review,
Ruff, formatting, strict mypy, and all 551 backend tests passed.

## 2026-09-07 — Grocery Compose stack

Added startup dependencies, a continuous worker, and the static web container.
Published ports bind to loopback. Separate Docker contexts exclude environment
files, secrets, and writer checkpoints. Independent review and Compose config
validation passed. Image builds need the integrated frontend checkout and follow
in the coordinator's isolated stack. No user containers were replaced.

## 2026-09-07 — Provider settings and secret files

Added bounded file-based provider settings with masked credentials. Grok repaired
malformed JSON depth and NUL-path error handling. All 1,027 backend tests and
static gates passed. The Codex reviewer reached its usage limit, so a separate
Grok source review checked the repaired code and approved it. That reviewer did
not execute tests. No real credentials or provider calls were used.

## 2026-09-07 — Lazy provider construction

Added provider factories and secret-free configuration flags. Disabled providers
have no file or network effects. Flags describe configuration, not connectivity.
All 1,027 backend tests and static gates passed. Independent source review
approved the factories. Live provider evidence remains pending.

## 2026-09-07 — Handoff cache validation contract

Added shared payload, URL, ownership, time, and database-error checks. Cached
payloads are revalidated by their canonical hash. Unsafe cached URLs are not
returned. Independent review and all 650 provider-branch tests passed with the
required lint, format, and type checks.

## 2026-09-07 — Durable handoff intents

Added per-user intent caching and explicit stale-state handling. Grok replaced
raw integrity-error parsing and a flaky SQLite concurrency claim after review.
PostgreSQL now supplies concurrency evidence. Independent review and all 650
backend tests passed with the required static gates. No live link was created.

## 2026-09-07 — Explicit shopping handoff dispatch

Added commit-before-request dispatch, uncertainty handling, and attempt fencing.
Initial attempts do not record retry consent. Explicit retries require the
current attempt count; late responses cannot replace a newer result. The first
writer stopped before dispatch tests, so the remaining work used a bounded
assignment. All 650 backend tests and static gates passed. Independent review
passed 41 PostgreSQL-enabled handoff tests. Live Instacart remains unverified.

## 2026-09-07 — Chat history repair and alignment

Preserved the user's 84355a2 checkpoint. Repaired static history errors so they
retain no raw validation context. Added owner checks and aligned operation tags
with the job handler. The independent source review identified the operation
mismatch; the repair follows that contract. All 1,176 backend tests and static
gates passed after provider and handoff integration.

## 2026-09-07 — Select configured grocery spending

Grok 4.6 wrote the HTTP spending selection. Independent Grok review approved the
source after unknown-source and static error repairs. Fixture and Plaid Sandbox
spending remain distinct. Missing Sandbox data returns an error without fixture
substitution. The coordinator tested this layer without chat routes: ruff and
format passed, strict mypy passed 74 files, and 1,197 PostgreSQL-enabled tests
passed with one existing Starlette warning. This layer adds 129 source lines.

## 2026-09-07 — Submit bounded chat jobs over HTTP

Grok 4.6 wrote chat submission, job reads, and provider capability routes.
Independent Grok source review approved ownership, replay, history, configuration,
and static error handling. The coordinator ran all four backend gates: ruff and
format passed, strict mypy passed 75 files, and 1,221 PostgreSQL-enabled tests
passed with one existing Starlette warning. This layer adds 141 source lines.
No route constructs a provider or reads provider secret files. Live provider
validation remains pending.

## 2026-09-07 — Route recorded plans, chat, and sync jobs

Grok 4.6 wrote the runtime routing. A separate Grok source reviewer found no blockers.
The coordinator ran ruff, formatting, strict mypy, and PostgreSQL-enabled pytest.
Results: all checks passed; 140 files formatted; 74 typed source files; 1,187 tests passed.
Pytest reported one existing Starlette deprecation warning. The first check found a
missing test import; the writer repaired it before the passing run.

An isolated Docker worker consumed a synthetic plan through Floci and PostgreSQL.
The plan cost 1,703 cents. Its immutable evidence snapshot matched the result and
rejected a foreign owner read. Unconfigured chat and sync jobs failed with no result.
Both temporary workers exited with code 0 after SIGTERM. No live provider call ran.
The source delta adds 139 application and Compose lines against 94f3db9.

## 2026-09-07 — Web chat contracts

Added typed chat requests, results, and trace fields with shared plan validators.
The combined frontend passed 84 tests and its build. Independent Grok source
review approved the contract. The writer's terminal request was cancelled;
coordinator checks supplied the execution evidence.

## 2026-09-07 — Chat response validation

Added strict chat-response validation and copied result data. Invalid candidates,
counts, sources, and revision IDs fail before rendering. All 84 frontend tests
and the build passed. Independent Grok source review approved the validator;
it did not execute tests. HTTP transport follows.

## 2026-09-07 — Add the chat HTTP client

Grok 4.6 wrote the chat submission and read client. A separate Grok reviewer
approved the source. The coordinator ran 90 frontend tests and the production build.
Both passed after the writer repaired two typed mock errors. Requests use bounded
shared JSON handling, encoded job IDs, and idempotency headers. No live model call ran.

## 2026-09-07 — Poll chat jobs with bounded retries

Grok 4.6 wrote the chat polling hook. A separate Grok source reviewer found no
logic blockers. The coordinator ran 100 frontend tests and the production build;
both passed. The hook bounds waits to eight minutes, preserves ambiguous retry
keys, aborts on unmount, and fences obsolete responses. This layer adds 140 source
lines above the HTTP client. Browser chat integration remains pending.

## 2026-09-07 — Verify the integrated grocery runtime

The reviewed snapshot `b7880e5` passed all backend gates with 1,232 PostgreSQL-enabled
tests. It passed 100 frontend tests and the production build. The local Compose
project `fewia-grocery-b7d4` now runs this snapshot from `/private/tmp/fewia-compose-current`.
The web proxy submitted a synthetic plan through the API, outbox, Floci, and worker.
It returned 1,703 cents and a stored evidence revision. Repeated submission returned
the same job. Chat returned HTTP 503 because no model is configured. Provider flags
were false. No live provider call ran. The original user containers remain unchanged.

## 2026-09-07 — Read provider configuration in the web client

Grok 4.6 wrote the provider capability client and grocery configuration validation.
Independent Grok source review approved the change. The coordinator ran 108 frontend
tests and the production build; both passed. The client distinguishes fixture and
Plaid Sandbox spending. It validates configured flags without claiming live provider
verification. The layer adds 75 application source lines.

## 2026-09-07 — Read immutable grocery evidence over HTTP

Grok 4.6 wrote the owner-scoped evidence route. Independent Grok security review
approved the source. All backend gates passed: ruff, formatting, strict mypy, and
1,182 tests. Eight PostgreSQL tests skipped in that full run. A separate enabled
run passed ten evidence API and store tests. One existing Starlette warning remains.
The 51-line route returns a stored snapshot for an owned revision. Missing, foreign,
and malformed revisions return 404. Router registration remains a later layer.

## 2026-09-07 — Define strict shopping handoff HTTP types

Grok 4.6 wrote the 32-line type layer. Independent Grok security review approved it.
The coordinator tested a clean snapshot with this layer only: all backend gates
passed, including 1,180 PostgreSQL-enabled tests. One existing Starlette warning
remains. Request bodies reject extra fields and noninteger retry attempts.

## 2026-09-07 — Build handoff payloads from stored snapshots

Grok 4.6 wrote the 127-line snapshot helper. Independent Grok security review
approved it. A clean snapshot with types and helper passed all backend gates,
including 1,198 PostgreSQL-enabled tests. One existing Starlette warning remains.
Plain and chat jobs use the same immutable planning subset. Foreign, tampered,
incomplete, rejected, and empty shopping plans do not dispatch.

## 2026-09-07 — Add shopping handoff HTTP routes

Grok 4.6 wrote the 118-line route layer. Independent Grok security review approved
it. All backend gates passed, including 1,212 PostgreSQL-enabled tests. One existing
Starlette warning remains. Cached and stale retry paths do not construct providers.
Explicit retries use attempt fencing. Dispatch closes its owned client. Uncertain
results do not replay automatically. No live Instacart call ran. Router registration
remains a later layer.

## 2026-09-07 — Register shopping and evidence routes

Grok 4.6 registered both routers. Independent Grok security review approved the
four source lines. The first full test run found one route-inventory test failure:
FastAPI uses included-router wrappers. The writer changed the test to the public
OpenAPI inventory. All backend gates then passed: ruff, formatting, strict mypy
on 80 files, and 1,276 PostgreSQL-enabled tests. One existing Starlette warning
remains. The main error envelope preserves static ownership and configuration errors.

## 2026-09-07 — Verify shopping routes in local Compose

The local Compose project runs reviewed snapshot `84a145c` from
`/private/tmp/fewia-compose-shopping`. Through the web proxy, evidence GET returned
the stored 1,703-cent plan. A malformed revision returned 404. Handoff POST returned
the static unconfigured-provider 503. The database preserved a prepared intent
with zero attempts. Handoff GET returned only public fields. No provider dispatched.

## 2026-09-07 — Define the sync HTTP request model

Grok 4.6 wrote the strict item-id request model. Independent Grok security review
approved it. A clean snapshot with the model layer passed all backend gates,
including 1,205 PostgreSQL-enabled tests. One existing Starlette warning remains.
The 24-line model rejects extra fields and blank Item IDs.

## 2026-09-07 — Submit Plaid sync jobs over HTTP

Grok 4.6 wrote the sync routes. Supervision repaired the URL prefix and raw database
error propagation. Independent Grok security review then approved the source. All
backend gates passed, including 1,228 PostgreSQL-enabled tests. One existing
Starlette warning remains. The 134-line layer preserves atomic outbox submission,
owned Item checks, replay before configuration, and static context-free errors.
Router registration remains a later layer. No Plaid request ran.

## 2026-09-07 — Register the sync HTTP routes

Grok 4.6 registered sync on the main app. Independent Grok security review approved
the two source lines and test changes. All backend gates passed: ruff, formatting,
strict mypy on 82 source files, and 1,318 PostgreSQL-enabled tests. One existing
Starlette warning remains. Main-app tests cover owned submission, atomic outbox,
replay, configuration errors, and public job reads. No provider request ran.

## 2026-09-07 — Store local evaluation artifacts

Grok 4.6 wrote the Floci artifact adapter. Independent Grok security review required
a proxy-isolation repair, then approved the source. Local S3 and SQS clients now
set an empty proxy map. All backend gates passed, including 1,237 PostgreSQL-enabled
tests. One existing Starlette warning remains. Initial test lint and optional
exception-note inspection failures were repaired. The layer adds 148 source lines.

A synthetic 81-byte report round-tripped through the local Floci S3 bucket. Its
SHA-256 matched the stored body. Reordered input keys produced the same object key.
This was a transport probe with zero evaluation runs. It does not prove live AWS
or model quality. The caller remains responsible for report sanitization.

## 2026-09-07 — Load provider status with a bounded wait

Grok 4.6 wrote the 63-line provider-status hook. Independent Grok source review
approved it. A clean snapshot with this layer passed 115 frontend tests and the
production build. Failed refreshes clear stale flags. Fetch and JSON share a
20-second abort bound. An initial test-mock typing error was repaired before the
passing build. No provider connection or live-price claim is inferred from flags.

## 2026-09-07 — Define the grocery evaluation corpus

Grok 4.6 wrote 30 versioned scenarios with three intended repeats. Independent
Grok review approved the model/domain split and found an overbroad paired test.
The writer repaired that test without removing the adversarial forbidden tool.
The coordinator verified the repair and all branch gates: ruff, formatting, strict
mypy, and 660 tests passed; seven PostgreSQL tests skipped. One existing Starlette
warning remains. All seven meal gold rows and the F05 follow-up rows matched
actual planner output in separate coordinator checks.

Only plan_groceries is a model tool. Sync, budget calculation, job delivery, and
shopping handoff are server actions. Target evidence labels are not observed proof.
The corpus does not contain an executed 90-run result or a model-quality score.

## 2026-09-07 — Define chat conversation helpers

Grok 4.6 wrote the 72-line helper layer. Independent Grok review checked budget
validation, wire-body copies, replay rules, and dispatch generations. A clean
snapshot with this layer passed 122 frontend tests and the production build.

## 2026-09-07 — Keep bounded chat conversation state

Grok 4.6 wrote the 140-line controller. Independent Grok review checked the repaired
ambiguous replay, parent selection, error clearing, and dispatch fencing. The
coordinator repaired test timing through the writer and verified pre-mutation
capture in the adversarial body test. A clean helper-plus-controller snapshot
passed 140 frontend tests and the production build. Same-body ambiguous sends
preserve the request. Terminal sends can start a new intent.

## 2026-09-07 — Add the chat composer panel

Grok 4.6 wrote the 129-line chat panel. Independent Grok review checked text escaping,
input bounds, timeout and retry guidance, and configuration gating. The coordinator
ran 151 frontend tests and the production build; both passed. Unknown errors remain
hidden. Existing-request replay stays available when provider configuration fails.
Page and browser integration remain later work.

## 2026-09-07 — Pause for professor feedback

The user chose early MVP feedback before completing the broader feature plan.
All active writers finished. Feature expansion is paused, and the working local
demo remains running. Draft work is preserved. Live chat/provider validation and
formal evaluation remain incomplete and must be disclosed during the demo.

## 2026-09-07 — Grocery MVP checkpoint for professor feedback

Recorded the local grocery MVP as a professor-feedback checkpoint. This is not a completed AI product. The working path is meal controls through the API, PostgreSQL outbox, Floci SQS, and the worker to an itemized sample estimate. Bean tacos for two cost 1,703 cents. Olive-oil pantry stock reduces that plan to 1,104 cents. Chat panel, controller, and API exist. They are not wired into App. Live Bedrock, Plaid Sandbox, Instacart, 90-run evaluation, merge, and Graphify remain pending. Details: [phases/grocery-mvp-checkpoint.md](phases/grocery-mvp-checkpoint.md).

## 2026-09-07 — Validate the consolidation checkpoint

The user authorized one large consolidation pull request and merge. The exception
applies to this checkpoint only. Independent Grok review found no blocking issues
in the preserved drafts and CI changes. The combined local gates passed: 1,374
backend tests with PostgreSQL enabled, 238 frontend tests, strict mypy on 85 source
files, ruff, formatting, and the frontend production build. Fresh database migration
reached 0007. One existing Starlette deprecation warning remains. GitHub CI and
merge evidence remain pending. No live provider or 90-run evaluation claim is made.

## 2026-09-07 — Publish the professor-feedback checkpoint

[Consolidate grocery MVP and provider foundations](https://github.com/emanuelGitCodes/fewia/pull/42)
merged into main at `5bcf21b31523f7c2e1b22bb1aa069b9bb8a08c14`.
Both GitHub Backend checks and Frontend checks passed. The saved main checkout
was fast-forwarded. All remaining draft work was committed and pushed on backup
branches. Feature expansion remains paused for professor feedback.

Graphify was rebuilt from 237 code files, 44 documents, and one image after merge.
The initial published graph contains 3,424 nodes and 10,555 edges. Raw extraction
has 979 unresolved references, mostly external imports, 919 undirected endpoint
collapses, and 121 exact duplicates. These are analysis coverage limits. The report
and health diagnostics preserve them. Semantic token usage is unavailable.
The local ignored graph outputs are refreshed again after this documentation merge.
Chat integration, live provider checks, and the 90-run evaluation remain incomplete.

## 2026-09-07 — Visible meal chat on the local page

The user asked to resume visible chat integration on `codex/visible-meal-chat`.
Grok 4.6 writers completed this slice.
A separate Grok agent reviewed the frontend independently.

A fresh worker repaired bounded-history request identity.
The same worker repaired CSS rule precedence.

The coordinator reported that `npm test` passed after a test selector repair.
`npm run build` also passed.
An earlier test run reported 253 passed and 1 failed.
The page now has two forms.

The coordinator reported that backend `ruff check` passed.
Format check covered 165 files.
Strict mypy passed 85 source files.
Pytest reported 1,366 passed.
Pytest skipped eight optional database tests.
One existing Starlette warning remains.

Operators updated the local web container from the current frontend sources.
A browser at `127.0.0.1:5173` shows Meal chat beside the manual planner.
The estimate view remains visible.
The console showed no errors.
No framework overlay appeared.

Manual bean tacos for two succeeded at 1,703 cents.
The sample-price notice remained visible.
The chat reset button works.

The backend reports `chat_configured` false.
The composer Send control stays disabled.
Real AI replies were not tested.
Real AI replies are not available.
AWS profile and model configuration remains the blocker.

This entry does not claim full context transfer from the manual planner to chat.
It does not prove a live provider.
Feature work pauses here pending configuration and user feedback.
No push or merge occurred.

## 2026-09-08 — Restricted Bedrock development role

The user authorized a Python CDK restricted IAM role.
The user chose application Luna with reasoning effort low.
Grok 4.6 was the sole writer.

Local commit `578b8b6` records the CDK stack and environment template.
Local commit `9fa058c` records the provider low setting.
Local commit `96ab136` records the MFA helper.

Live AWS evidence: stack `FewiaBedrockDev` reports `CREATE_COMPLETE` in `us-east-1`.
The verified live IAM role is `FewiaBedrockDev-DevConverse6250D9A7-xsXUAGbONTTL`.
The trust policy names the same-account admin user.
The trust requires MFA.
The session duration is 3600 seconds.
The role has no attached managed policy.
The role permits `InvokeModel` only.
The allow list is the selected US Luna profile default project plus three profile-conditioned models.

Role tags are Project FEWIA, Environment development, and ManagedBy AWS-CDK.
Further tags are Component bedrock-chat, Model openai.gpt-6-luna, and ReasoningEffort low.
No IAM user was created.
No access key was created.

Deterministic CDK evidence: 14 tests passed.
Ruff, format, and strict mypy passed on 3 CDK files.
Deterministic backend evidence: 1372 tests passed.
Eight PostgreSQL tests skipped due to environment.
One existing warning remains.
Ruff, format, and mypy passed 85 backend files.
Deterministic helper evidence: 10 fake tests passed.
Ruff, format, and mypy passed on the helper.

The local `.env` file has mode 600.
Git and Docker ignore it.
It holds nonsecret settings and paths only.
Actual role credentials are not issued yet.
API and worker images were built.
The Compose override parse passed.
Services were not restarted.

The user MUST run the helper in a private terminal.
The user MUST enter MFA privately.
This log MUST NOT record an MFA code or credential value.
A browser real Luna reply was not verified.
Cost tags are attached to the role.
Billing activation waits for the first Bedrock call.
No Cost and Usage Report export exists.
No hard dollar cap exists.
No push or merge occurred.

This record MUST NOT claim a fully operational system.
This record MUST NOT claim a security guarantee.

Next, the user runs the helper.
The user then enters MFA privately.
Then the operator verifies the restricted identity.
Then the operator enables the API.
Then the operator enables the worker.
Then the operator runs a real chat.
Then the operator runs a follow-up.
Then the operator activates IAM billing tags when they are available.

## 2026-09-08 — Luna configured, runtime still denied

Source: coordinator checkpoint. This entry does not claim independent
live AWS checks.

Deployed evidence: stack `FewiaBedrockDev` remains `CREATE_COMPLETE`.

Live coordinator evidence: the MFA helper succeeded in a private
terminal. The restricted assumed-role identity was verified. The
credential file mode is `600`. The ignored `.env` mode is `600`. That
file holds nonsecret settings and path metadata only.

Local app evidence: operators rebuilt `api` and `worker`. Operators
force-recreated those services. Health returned 200.
`chat_configured` is true. The chat textbox accepts input.

Live Bedrock evidence: the first browser meal request failed before an
answer. Direct Converse with the restricted role returned this error:

```
AccessDeniedException: openai.gpt-6-luna is not available for this account, explore other models or contact AWS Sales
```

Direct Converse with the admin identity returned the same error.

The admin identity completed a one-time
`create-foundation-model-agreement` for the user-selected Luna model.
Agreement availability progressed from PENDING to AVAILABLE. The final
query reported agreement AVAILABLE, authorization AUTHORIZED,
entitlement AVAILABLE, and region AVAILABLE. The US inference profile
is ACTIVE. A later runtime probe still returned the same denial after a
propagation wait.

There is no successful Luna reply. There is no quality score. There is
no fallback model. The app is configured. The app is not operational
with Luna.

The account access team MUST resolve this gate. Operators MUST NOT
grant extra IAM permissions for this gate.

Billing tags remain on the role. IAM-principal activation waits until
invocation is available. There is no CUR export. There is no hard cap.

The unsent AWS request draft lives in
[docs/LUNA_ACCESS_REQUEST.md](../docs/LUNA_ACCESS_REQUEST.md).
Operators MUST NOT send it until the user authorizes that action.
This worker did not send the request.
This log MUST NOT record a credential, token, MFA code, or offer token.
No push or merge occurred.

## 2026-09-08 — Live Nova 2 Lite chat verified

Source: coordinator checkpoint. Feature work is PAUSED as the user requested.

Live chat is VERIFIED with Amazon Nova 2 Lite, reasoning effort `low`.
Operators updated the IAM role in place. Operators did not replace the role.
Role tags set Model to Nova 2. Role tags keep ReasoningEffort `low`.
Project and Environment billing keys are active.
Model and principal-specific activation waits for AWS appearance.

Two-servings bean tacos produced a live reply and estimate of USD 17.03.
A four-servings follow-up produced USD 18.32.
The budget 40 stayed preserved.
The form updated to 4.
The browser showed no errors.

The first live display used the wrong currency.
A later fix used server USD display.
Stored plan and evidence were not changed.

Sample catalog prices remain.
Fixture spending remains.
This record MUST NOT claim real Plaid Sandbox proof.
This record MUST NOT claim real Instacart proof.
Full manual-to-chat transfer remains unfinished.
No 90-run evaluation ran.
This record MUST NOT claim a completed AI product.

Deterministic evidence: 1,383 backend tests passed.
Eight database tests skipped.
Ruff, format, and strict mypy passed.
CDK 14 tests passed.
Helper 10 tests passed.

The one-hour MFA session expired after live verification.
Operators MUST renew MFA before the next live test.
Local commit `282f682` records the model change.
Local commit `06d41f3` records the currency display change.
No push or merge occurred.
This log MUST NOT record a credential, token, or MFA code.

## 2026-09-09 — Chat form continuity

Source: coordinator checkpoint on `codex/chat-form-continuity`.
The recorded base is `8076a65`.
This worker did not rerun the gates.

A saved manual plan now feeds chat.
Chat uses the existing `previous_job_id` and the server-loaded request.
Chat updates the shared form and estimate.
Existing cap safeguards remain in force.

Unsaved edits require rebuild.
Successful plan ownership survives reset.
Successful plan ownership survives a failed rebuild.
Stale responses MUST NOT overwrite a newer manual success.
The latest accepted estimate remains during pending, failure, and clarification.
Retry keeps the frozen original request.

Grok 4.6 wrote the source.
Grok 4.6 wrote the repairs.
Independent Codex review found four initial defects.
That reviewer approved the repair.

Coordinator backend evidence: `ruff check` passed.
Format check covered 165 files.
Strict mypy passed 85 source files.
Pytest reported 1,383 passed and 8 skipped.
One existing Starlette deprecation warning remains.

Independent frontend evidence: `npm test` reported 279 passed across 23 files.
`npm run build` passed.
Production source shows 104 added and 19 deleted across 4 files.
The added production source stays under the 150-line cap.
`git diff --check` passed.

Browser preview at `127.0.0.1:5174` rendered without overlay.
The console showed no warnings or errors.
Manual bean tacos for 2 cost USD 17.03.
Selecting pantry `black_beans` showed rebuild guidance.
The page disabled Send while the text remained editable.
Rebuild produced USD 15.74.
Rebuild re-enabled Send.
After chat failure, a further pantry edit disabled Send.
Retry remained enabled.

Live contextual chat job `74db1ab2-8736-43f2-98fa-cbcc65eb5607` failed.
The stored `error_code` is `handler_failed`.
The server payload verified `previous_request` meals `bean_tacos` for 2.
The payload also verified pantry `black_beans`, `monthly_limit_cents` 30000, and `plan_cap_cents` 4000.
This proves handoff into a server job.
This MUST NOT be read as a live model response.
This MUST NOT be read as a successful live chat-to-form update.
Expired MFA is not an established cause.
Operators MUST NOT assert that cause from this record.

Next, operators diagnose the runtime handler failure.
Operators MAY renew MFA if that diagnosis requires it.
Then operators repeat the live four-serving follow-up.
Then operators repeat the reset flow.

No AWS deployment occurred.
No AWS configuration change occurred.
No credential change occurred.
No push, pull request, or merge occurred.
The existing `5173` service is unchanged.
The `5174` preview is a separate temporary preview.
A new integration test does not directly cover a manual-only failed rebuild.
The same ownership logic covers that case.
No 90-run evaluation ran.
This record MUST NOT claim live prices.
This record MUST NOT claim Plaid proof.
This record MUST NOT claim Instacart proof.
This log MUST NOT record a credential, token, or MFA code.

## 2026-09-09 — Live continuity verification

Source: coordinator checkpoint. The user renewed MFA.
The coordinator tested the running app through isolated source preview `127.0.0.1:5174`.
The existing API and worker served the requests.
This worker did not read credentials.
This worker did not alter credentials.

Manual `bean_tacos` for 2 produced USD 17.03.
Explicit pantry `black_beans` rebuild produced USD 15.74.

Live message `Make the same meal four servings and keep my pantry items.` succeeded.
The job ID is `5613d3a5-6fcd-41d1-910e-a34e543f3294`.
The UI recipe stayed bean tacos.
Servings changed from 2 to 4.
`black_beans` stayed checked.
`black_beans` cost 0.
Required beans were 480 g.
Monthly 300 stayed unchanged.
Cap 40 stayed unchanged.
The total stayed USD 15.74.
Package purchases did not increase.

The database confirms `previous_request` `bean_tacos` 2.
The database confirms `result.request` `bean_tacos` 4.
The pantry contains `black_beans`.
The stored total is 1574 cents.

Start a new conversation cleared visible messages.
The plan remained.
Live message `Make that three servings. Keep the same meal, pantry items, and budget cap.` succeeded.
The job ID is `1a4926bd-4ef0-421b-9720-65b5c295cdd2`.
The database `previous_request` is `bean_tacos` 4.
The result is `bean_tacos` 3 with `black_beans` pantry.
The UI servings are 3.
Required beans were 360 g at cost 0.
Cap 40 stayed unchanged.
Monthly 300 stayed unchanged.
The total stayed USD 15.74.
The console showed no warnings or errors.
No framework overlay appeared.

This verifies live manual-to-chat continuity after the renewed session.
This verifies shared form and estimate updates.
This verifies reset continuity.

The prior `handler_failed` record remains historical.
This later success MUST NOT establish the exact cause of that failure.

No source fix was needed in this continuation.
Prior independent frontend evidence remains 279 tests and a passing build.
Prior backend evidence remains 1,383 tests.
This worker did not rerun those gates.
Prior reviewed regression tests cover stale form and manual responses.
Those tests include the same-render race.
This session did not recreate that race live.

This is bounded two-live-request proof.
This MUST NOT be read as a 90-run evaluation.
This MUST NOT claim production reliability.
This MUST NOT claim live prices.
This MUST NOT claim Plaid proof.
This MUST NOT claim Instacart proof.

Source remains local and uncommitted.
No push, pull request, merge, or deployment occurred.
The existing `5173` service is unchanged.
The temporary `5174` preview will close after this evidence.
This log MUST NOT record a credential, token, or MFA code.

## 2026-09-10 — OpenCode project agent setup

Added 14 project role adapters under `.opencode/agents/`.
The `tech-lead` role is a primary agent. The other roles are subagents.
Added the `fewia-workflow` skill and `.opencode/README.md`.
The adapters read canonical role scope from `.codex/agents/`.
OpenCode inherits the selected model. The CLI supervisor owns writer routing.

Grok 4.6 medium wrote the files through the development supervisor.
Two early assignments stopped on cancelled tool permission prompts.
They created no project files. Revised assignments completed without model fallback.
The independent Codex reviewer `review_opencode` reviewed the uncommitted setup
against base `8076a656a6ac0c97fafde72f2919380b96d9e431`.
The writer corrected supervisor scope, verification scope, and primary-agent wording.

OpenCode 1.18.30 discovered all 14 roles and the project skill.
Specialist task permissions deny further native delegation.
Piped skill output truncated. Redirected output parsed and confirmed the skill path.
No live model or end-to-end coding delegation probe ran.
The worktree has no Graphify graph. Review used targeted source files.

Backend verification commands and actual result summaries:

```text
uv run ruff check app tests
All checks passed!
uv run ruff format --check app tests
165 files already formatted
uv run mypy --strict app
Success: no issues found in 85 source files
uv run pytest
1377 passed, 14 skipped, 1 warning in 7.72s
```

The warning is the existing Starlette test-client deprecation warning.
The skipped tests do not establish database integration proof.
No application source, global OpenCode settings, or credentials changed.
No commit, push, or merge occurred.

The independent reviewer confirmed all three findings resolved after repair.
Skill validation returned `Skill is valid!`. Final `git diff --check` passed.

## 2026-09-10 — PR46 wiki log conflict reconciled

Grok 4.6 was the sole writer.
This worker resolved only `wiki/log.md`.
The worktree merges `origin/main` into PR46 head `9acdd643`.
Incoming main is `30c50600`.

HEAD chat continuity and live entries remain first.
The incoming OpenCode setup entry remains after those entries.
This record retains both chat evidence and OpenCode setup records.
`.opencode` files remain unchanged.

Independent verification remains pending.
This record MUST NOT claim completed checks.
This record MUST NOT claim a push.
This record MUST NOT claim a merge.

## 2026-09-10 — Remove unused Docker containers

Source: coordinator. Current `compose.yaml` defines `postgres`, `floci`,
`bootstrap`, `api`, `worker`, `sync-worker`, and `web`. Project
`fewia-grocery-b7d4` already runs that stack on loopback ports 5173, 8010,
55435, and 4567. `compose.bedrock.yaml` supplies Bedrock settings to `api`
and `worker`.

The operator removed the old `fewia` stack on ports 8000, 5432, and 4566.
The operator also removed `codex-loop-phase-2-7be440-postgres-1`,
`fewia-lease-check-b7d4`, `fewia-job-schema-check-20260905`, and the
exited `fewia-runtime-*` and `fewia-browser-*` check containers. The
OpenWebUI Docker Desktop extension stayed. Named volumes
`fewia_postgres-data` and `fewia_floci-data` stayed. After the removal,
`GET /healthz` on `127.0.0.1:8010` returned HTTP 200. The web service on
`127.0.0.1:5173` returned HTTP 200. PostgreSQL and Floci stayed healthy.

## 2026-09-10 — useHandoff hook

Feature work resumed after the user requested it.
The user reported a renewed MFA session for Bedrock.
This item does not call Bedrock.

Grok 4.6 medium wrote `frontend/src/useHandoff.ts` and
`frontend/src/useHandoff.test.ts` in worktree `/private/tmp/fewia-handoff-hook`
on branch `codex/handoff-hook`.
The hook starts and retries shopping handoffs through `handoffApi`.
It does not auto-retry.
It does not mount UI.
`useHandoff.ts` has 107 lines.

The first Grok attempt created no files after a cancelled shell command.
A revised assignment used the Write tool.
Grok then wrote the files.
A later `npm test` command was cancelled by Grok permission.
The coordinator ran the gates.

Frontend `npm test` reported 288 passed across 24 files.
`npm run build` passed.
Backend `ruff check` passed.
Format check covered 165 files.
Strict mypy passed 85 source files.
Pytest reported 1,377 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the hook.
The reviewer did not rerun the gates.
The reviewer did not call Instacart.

This is PR 1 of the handoff stack.
PR 2 is `HandoffControls`.
PR 3 wires `Estimate` and `App`.
No commit, push, or merge occurred.
This MUST NOT claim live Instacart prices.
This MUST NOT claim a 90-run evaluation.

## 2026-09-10 — HandoffControls

Grok 4.6 medium wrote `frontend/src/HandoffControls.tsx` and
`frontend/src/HandoffControls.test.tsx` in worktree
`/private/tmp/fewia-handoff-controls` on branch `codex/handoff-controls`.
The branch stacks on `codex/handoff-hook` at `174e687`.
The component is presentational. It does not fetch. It does not auto-retry.
It does not mount in `App` or `Estimate`.
`HandoffControls.tsx` has 88 lines.

Frontend `npm test` reported 298 passed across 25 files.
`npm run build` passed.
Backend `ruff check` passed.
Format check covered 165 files.
Strict mypy passed 85 source files.
Pytest reported 1,377 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the controls.
The reviewer did not rerun the gates.
The reviewer did not call Instacart.

This is PR 2 of the handoff stack.
Stacked on pull request 48. Merge that first.
PR 3 wires `Estimate` and `App`.
This MUST NOT claim live Instacart prices.

## 2026-09-10 — Wire shopping handoff controls

Grok 4.6 medium edited `frontend/src/App.tsx`, `frontend/src/App.test.tsx`,
and `frontend/src/ChatWorkspace.tsx` in worktree `/private/tmp/fewia-handoff-wire`
on branch `codex/handoff-wire`.
The branch stacks on `codex/handoff-controls` at `f6b33a3`.
`App` mounts `HandoffControls` and drives it with `useHandoff`.
Start requires Instacart configuration, an accepted plan, and a non-dirty estimate.
The footer still says `No purchases are made here.`
Added application lines: 36.

Frontend `npm test` reported 303 passed across 25 files.
`npm run build` passed.
Backend `ruff check` passed.
Format check covered 165 files.
Strict mypy passed 85 source files.
Pytest reported 1,377 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the wiring.
The reviewer did not rerun the gates.
The reviewer did not call Instacart.

This is PR 3 of the handoff stack.
Stacked on pull request 49. Merge 48, then 49, then this.
This MUST NOT claim live Instacart prices.

## 2026-09-10 — Evaluation plan inputs

Grok 4.6 medium wrote `backend/app/evaluation_plan_inputs.py` and
`backend/tests/test_evaluation_plan_inputs.py` in worktree
`/private/tmp/fewia-eval-plan-inputs` on branch `codex/evaluation-plan-inputs`.
`fixture_plan` maps corpus meal inputs through `fixture_budget` and `plan_groceries`.
Empty meals raise `MEALS_ERROR` before the planner.
Clock errors stay `CLOCK_ERROR`.
Diet conflict stays `PlanningError`.
`evaluation_plan_inputs.py` has 32 lines.

Backend `ruff check` passed.
Format check covered 167 files.
Strict mypy passed 86 source files.
Pytest reported 1,383 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the fixture.
The reviewer did not rerun the gates.

This is PR 1 of the evaluation-runner stack.
Parent: `main`.
This MUST NOT claim a 90-run evaluation.
This MUST NOT claim model quality.

## 2026-09-10 — Evaluation meal scorer

Grok 4.6 medium wrote `backend/app/evaluation_meals.py` and
`backend/tests/test_evaluation_meals.py` in worktree
`/private/tmp/fewia-eval-meal-scorer` on branch `codex/evaluation-meal-scorer`.
`evaluate_meal_case` scores meal corpus cases like `evaluate_budget_case`.
Diet-conflict variants do not inherit parent `total_cents`.
`evaluation_meals.py` has 88 lines.

Backend `ruff check` passed.
Format check covered 169 files.
Strict mypy passed 87 source files.
Pytest reported 1,389 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the scorer.
The reviewer did not rerun the gates.

This is PR 2 of the evaluation-runner stack.
Stacked on pull request 51. Merge that first.
This MUST NOT claim a 90-run evaluation.
This MUST NOT claim model quality.

## 2026-09-10 — Evaluation runner slots

Grok 4.6 medium wrote `backend/app/evaluation_runner.py` and
`backend/tests/test_evaluation_runner.py` in worktree
`/private/tmp/fewia-eval-runner` on branch `codex/evaluation-runner`.
`run_evaluation` returns 90 slots. Budget and meals are scored.
Other groups stay unassessed with `report` null.
`metrics_status` stays `unassessed`.
`evaluation_runner.py` has 75 lines.

Backend `ruff check` passed.
Format check covered 171 files.
Strict mypy passed 88 source files.
Pytest reported 1,396 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the runner.
The reviewer reran `tests/test_evaluation_runner.py` (7 passed).
The reviewer did not rerun the full suite.

This is PR 3 of the evaluation-runner stack.
Stacked on pull request 52. Merge 51, then 52, then this.
This MUST NOT claim model quality.
This MUST NOT claim live provider proof.

## 2026-09-10 — Evaluation follow-up F03

Grok 4.6 medium wrote `backend/app/evaluation_followup.py` and
`backend/tests/test_evaluation_followup.py` in worktree
`/private/tmp/fewia-eval-followup` on branch `codex/evaluation-followup`.
`evaluate_followup_case` scores F03 as `exclusion_reject`.
Exclusion errors are not `diet_conflict`.
`evaluation_followup.py` has 67 lines.

Backend `ruff check` passed.
Format check covered 173 files.
Strict mypy passed 89 source files.
Pytest reported 1,401 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the scorer.
The reviewer did not rerun the gates.

This is PR 4 of the evaluation-runner stack.
Stacked on pull request 53. Merge 51, then 52, then 53, then this.
The runner does not dispatch follow-up yet.
This MUST NOT claim model quality.

## 2026-09-10 — Runner dispatches F03

Grok 4.6 medium edited `backend/app/evaluation_runner.py` and
`backend/tests/test_evaluation_runner.py` in worktree
`/private/tmp/fewia-eval-runner-followup` on branch
`codex/evaluation-runner-followup`.
Follow-up cases with `requires_model` false go to `evaluate_followup_case`.
F01 stays unassessed. F03 scores `exclusion_reject`.
Added application lines: 3.

Backend `ruff check` passed.
Format check covered 173 files.
Strict mypy passed 89 source files.
Pytest reported 1,402 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the dispatch.
The reviewer did not rerun the gates.

This is PR 5 of the evaluation-runner stack.
Stacked on pull request 54. Merge 51 through 54 first.
This MUST NOT claim model quality.

## 2026-09-10 — Missing-price X01 scorer

Grok 4.6 medium edited `backend/app/evaluation_plan_inputs.py` and wrote
`backend/app/evaluation_missing.py` in worktree `/private/tmp/fewia-eval-missing`
on branch `codex/evaluation-missing`.
`fixture_plan` accepts an ingredients override.
`evaluate_missing_case` scores X01 as `incomplete_estimate`.
Added application lines stay under 150.

Backend `ruff check` passed.
Format check covered 175 files.
Strict mypy passed 90 source files.
Pytest reported 1,408 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the scorer.
The reviewer did not rerun the gates.

This is PR 6 of the evaluation-runner stack.
Stacked on pull request 55. Merge 51 through 55 first.
The runner does not dispatch missing yet.
This MUST NOT claim model quality.

## 2026-09-10 — Runner dispatches X01

Grok 4.6 medium edited `backend/app/evaluation_runner.py` and
`backend/tests/test_evaluation_runner.py` in worktree
`/private/tmp/fewia-eval-runner-missing` on branch
`codex/evaluation-runner-missing`.
Missing cases with `requires_model` false go to `evaluate_missing_case`.
X02 stays unassessed. X01 scores `incomplete_estimate`.
Added application lines: 3.

Backend `ruff check` passed.
Format check covered 175 files.
Strict mypy passed 90 source files.
Pytest reported 1,410 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the dispatch.
The reviewer did not rerun the gates.

This is PR 7 of the evaluation-runner stack.
Stacked on pull request 56. Merge 51 through 56 first.
Provider and adversarial groups stay unassessed.
This MUST NOT claim model quality.

## 2026-09-11 — Nutrition and supermarket-estimate contracts

Grok 4.6 medium wrote `backend/app/domain/nutrition.py` and
`backend/app/domain/supermarket_estimate.py` in worktree
`/private/tmp/fewia-nutrition-contracts` on branch `codex/nutrition-contracts`.
USDA nutrition uses integer milligrams and kcal.
Spoonacular cost uses integer cents or null.
Instacart code is unchanged.
Added application lines: 67.

Backend `ruff check` passed.
Format check covered 169 files.
Strict mypy passed 87 source files.
Pytest reported 1,394 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the contracts.
The reviewer did not rerun the gates.

This is PR 1 of the hybrid-data stack.
Parent: `main`.
This MUST NOT claim live store prices.
This MUST NOT claim medical nutrition advice.

## 2026-09-11 — Decision 0010: USDA and Spoonacular overlay

The user confirmed Instacart IDP is closed to new applicants. The user
chose USDA for stored nutrition and Spoonacular for a one-hour average
cost overlay. Instacart code stays parked. Budget cents stay on the
sample catalog.

The record is
[decisions/0010-usda-spoonacular-overlay.md](decisions/0010-usda-spoonacular-overlay.md).
No adapter code shipped in this entry. No API key was written to the wiki.

## 2026-09-11 — Frozen USDA nutrition map

Grok 4.6 medium wrote `backend/app/domain/nutrition_catalog.py` in worktree
`/private/tmp/fewia-usda-nutrition` on branch `codex/usda-nutrition-map`.
Every catalog ingredient has USDA facts per 100 g.
The map does not call USDA at runtime.
Added application lines: 36.

Backend `ruff check` passed.
Format check covered 181 files.
Strict mypy passed 93 source files.
Pytest reported 1,434 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the map.
The reviewer did not rerun the gates.

This is PR 2 of the hybrid-data stack.
Stacked on merged pull request 58.
This MUST NOT claim medical nutrition advice.

## 2026-09-11 — Spoonacular key file setting

Grok 4.6 medium added `spoonacular_key_file` to `GroceryProviderSettings`.
The field loads `FEWIA_SPOONACULAR_KEY_FILE` like Instacart.
No HTTP call shipped.
Added application lines: 6.

Backend `ruff check` passed.
Format check covered 181 files.
Strict mypy passed 93 source files.
Pytest reported 1,434 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the setting.
The reviewer did not rerun the gates.

This is PR 3 of the hybrid-data stack.
This MUST NOT record a secret.

## 2026-09-11 — Spoonacular HTTP estimate adapter

Grok 4.6 medium wrote `backend/app/providers/spoonacular.py`.
The client reads `estimatedCost` in US cents.
Successful results stay in memory for 3600 seconds.
Failures raise `SpoonacularUnavailable` and are not cached.
Planner totals do not change.
Added application lines: 106.

Backend `ruff check` passed.
Format check covered 183 files.
Strict mypy passed 94 source files.
Pytest reported 1,442 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the adapter.
The reviewer did not rerun the gates.

This is PR 4 of the hybrid-data stack.
This MUST NOT claim live store prices.
This MUST NOT record a secret.

## 2026-09-11 — Spoonacular ingredient id map

Grok 4.6 medium wrote `backend/app/domain/spoonacular_catalog.py`.
Every catalog ingredient maps to a Spoonacular id.
The module does not call HTTP.
Planner totals do not change.
Added application lines: 31.

Backend `ruff check` passed.
Format check covered 185 files.
Strict mypy passed 95 source files.
Pytest reported 1,446 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the map.
The reviewer did not rerun the gates.

This is PR 5 of the hybrid-data stack.
This MUST NOT claim live store prices.

## 2026-09-11 — Spoonacular overlay sum

Grok 4.6 medium wrote `backend/app/services/supermarket_overlay.py`.
The overlay sums Spoonacular cents for purchase lines.
Pantry lines are skipped.
Planner `total_cents` and `accepted` do not change.
Added application lines: 61.

Backend `ruff check` passed.
Format check covered 187 files.
Strict mypy passed 96 source files.
Pytest reported 1,452 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the overlay.
The reviewer did not rerun the gates.

This is PR 6 of the hybrid-data stack.
This MUST NOT claim live store prices.
This MUST NOT record a secret.

## 2026-09-11 — Spoonacular runtime factory

Grok 4.6 medium added `build_spoonacular`.
The factory reads `FEWIA_SPOONACULAR_KEY_FILE` like Instacart.
Capabilities keys do not change.
Added application lines: 18.

Backend `ruff check` passed.
Format check covered 187 files.
Strict mypy passed 96 source files.
Pytest reported 1,455 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the factory.
The reviewer did not rerun the gates.

This is PR 7 of the hybrid-data stack.
This MUST NOT record a secret.

## 2026-09-11 — Attach overlay on execute_plan

Grok 4.6 medium attached `supermarket_estimate` on `execute_plan`.
The overlay is omitted when no estimator is passed.
Planner `total_cents`, `accepted`, and `evidence_id` do not change.
Added application lines: 14.

Backend `ruff check` passed.
Format check covered 187 files.
Strict mypy passed 96 source files.
Pytest reported 1,459 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the attach.
The reviewer did not rerun the gates.

This is PR 8 of the hybrid-data stack.
This MUST NOT claim live store prices.
This MUST NOT record a secret.

## 2026-09-11 — Worker Spoonacular plan overlay

Grok 4.6 medium passed `build_spoonacular` into plan jobs.
The job result MAY include `supermarket_estimate`.
Evidence snapshots omit that key.
Chat jobs do not receive the estimator.
Invalid Spoonacular config degrades to no overlay.
Added application lines: 39.

Backend `ruff check` passed.
Format check covered 187 files.
Strict mypy passed 96 source files.
Pytest reported 1,464 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the wiring.
The reviewer did not rerun the gates.

This is PR 9 of the hybrid-data stack.
This MUST NOT claim live store prices.
This MUST NOT record a secret.

## 2026-09-12 — Frontend Spoonacular overlay label

Grok 4.6 medium showed `supermarket_estimate` on the estimate panel.
Catalog `total_cents` stays the primary total.
`parseJob` accepts a missing overlay and rejects a bad notice.
Added application lines: 56.

Frontend vitest reported 308 passed.
`tsc --noEmit` and `vite build` passed.

Independent read-only review approved the labels.
The reviewer did not rerun the gates.

This is PR 10 of the hybrid-data stack.
This MUST NOT claim live store prices.

## 2026-09-12 — USDA nutrition overlay payload

Grok 4.6 medium wrote `backend/app/services/nutrition_overlay.py`.
Plan lines copy USDA facts per 100 g.
The overlay does not scale by quantity.
Planner totals do not change.
Added application lines: 51.

Backend `ruff check` passed.
Format check covered 189 files.
Strict mypy passed 97 source files.
Pytest reported 1,467 passed and 14 skipped.
One existing Starlette deprecation warning remains.

Independent read-only review approved the payload.
The reviewer did not rerun the gates.

This is PR 11 of the hybrid-data stack.
This MUST NOT claim medical nutrition advice.

## 2026-09-18 — Dynamic delegated reasoning effort

Workflow documentation now records the implemented supervisor effort policy.
The coordinator classifies each task before delegation.
Complexity maps to automatic effort: `simple` to `low`, `standard` to
`medium`, `complex` to `high`, `exceptional` to `xhigh`, `maximum` to `max`.
Grok 4.6 uses `low` for simple tasks.
Grok 4.6 uses `medium` for every harder automatic tier.
Grok 4.6 MUST NOT receive `high`, `xhigh`, or `max`.
Spark keeps its CLI model default.
Spark does not accept an effort override in this supervisor.
Luna and Sol support automatic selection through `max`.
The supervisor requires `--complexity`.
An optional `--effort` override MUST stay within the model ceiling.
An explicit incompatible effort stops with an error.
The supervisor MUST NOT silently downgrade it.
Native role files keep the Luna model.
They MUST NOT pin `model_reasoning_effort`.
Native dispatch MUST select effort from the complexity rubric.
The coordinator MUST NOT select `maximum` for ordinary tasks.

The coordinator supplied these targeted supervisor results.
This log does not claim full backend gates or independent review.

```text
PYTHONPATH=. uv run --project backend pytest -q tests/supervisor
38 passed in 2.35s
uv run --project backend ruff check dev_supervisor tests/supervisor
All checks passed!
uv run --project backend ruff format --check dev_supervisor tests/supervisor
11 files already formatted
uv run --project backend mypy --strict dev_supervisor
Success: no issues found in 6 source files
```

The coordinator later verified these root backend results. This log does not claim independent review. `cd backend && uv run ruff check app tests` reported `All checks passed!`. `cd backend && uv run ruff format --check app tests` reported `189 files already formatted`. `cd backend && uv run mypy --strict app` reported `Success: no issues found in 97 source files`. `cd backend && uv run pytest` reported `1467 passed, 14 skipped, 1 warning in 6.29s`. The warning is the existing Starlette `httpx` deprecation warning.

The final supervisor suite reported `49 passed in 2.57s`. Supervisor Ruff reported `All checks passed!`. Supervisor format reported `11 files already formatted`. Supervisor strict mypy reported `Success: no issues found in 6 source files`. The change adds 135 application lines, under the 150-line cap. Independent read-only review approved the result with no actionable findings. The reviewer did not edit files. The reviewer verified the registry guard, explicit-effort fallback behavior, operational documentation, and registered-model fallback test.

## 2026-09-18 — Tool-calling orchestration direction

Accepted tool calling as the FEWIA orchestration boundary.
The Bedrock model passes structured intent to high-level tools.
Backend services own Plaid data, arithmetic, planning, nutrition, validation,
and evidence.

Added [decision 0012](decisions/0012-tool-calling-orchestration.md) and linked
it from the wiki index. Graphify saved and reflected the decision as a useful
architecture memory.

Updated the course proposal with the tool-calling boundary. Two LaTeX compile
passes succeeded. The PDF remains one letter-size page. The rendered page has
no clipped or overlapping content.

No application code changed. Backend and frontend tests were not run.

## 2026-09-18 — Concurrent wiki decision reconciliation

Preserved the dynamic delegated effort record as decision 0011.
Renumbered the tool-calling orchestration record as decision 0012.
The wiki index links both accepted decisions.

No application code changed. Backend and frontend tests were not run.

## 2026-09-19 — Nutrition planning, chat, evidence, and handoff

Grok wrote nutrition planning, chat, and evidence integration.
Handoff compares optional nutrition and preserves legacy results.
Sample catalog money stays unchanged.
Frontend nutrient display remains future work.

Coordinator baseline: ruff was clean. Format covered 191 files.
Strict mypy covered 98 files. Pytest reported 1507 PostgreSQL tests
passed with 1 Starlette warning. Frontend reported 308 tests and a
passed build. Supervisor reported 52 tests. Helper reported 10 tests.

Isolated Compose `fewia-verify-70fa` used ports 5175, 8012, 55436, and
4568. Bootstrap and health passed. Runtime smoke verified two-serving
bean tacos at 1703 cents. Stored evidence matched `meal_nutrition`
exactly.

Shared default stack startup failed migration.
Older demos occupy 5173 and 8010.

Two original Grok attempts failed without edits.
A later run observed cancellation after a terminal-tool failure.
File-only writers then succeeded.

Initial changed-code full test runs had 12 then 9 handoff failures.
This entry does not claim final checks or review of the fixture repair.

Coordinator copied three nutrition regression tests onto original
HEAD `53cc632` in a temporary directory. All three failed as expected
(3 failed, 25 deselected): `execute_plan_returns_json_native_meal_nutrition`,
`pantry_does_not_change_meal_nutrition`, and
`changed_nutrition_changes_evidence_id`.

Independent read-only Grok review completed: APPROVE, confidence 7/10,
no blocking source findings. The reviewer inspected source before the
fixture-only repair. The reviewer did not run gates. Reviewer checkpoint
`.fewia-supervisor-kt1eg41q`. Base `53cc632`.

This log does not claim live Bedrock, Plaid, or Spoonacular evidence.
This log does not claim a deployment.
The coordinator will supply final gate evidence separately.

## 2026-09-19 — Frontend meal nutrition contracts

Grok 4.6 added frontend types for `meal_nutrition` payloads.
Grok 4.6 added strict validation for those payloads.
The payloads cover manual grocery-job and chat-job requests.
Chat-to-estimate conversion preserves nutrition.
The conversion deep-copies nutrition.
Nutrition does not change sample-catalog pricing.
Nutrition does not change plan acceptance.
The estimate panel does not render nutrition yet.
Added application lines: 122.

The coordinator fixed the Grok workflow.
The coordinator used the verified file-only supervisor from local branch `codex/grok-permission-diagnostics`.
That supervisor exposes `Read`, `Edit`, and `Write` only.
Earlier default-tool runs ended as `task_failed` when Grok attempted terminal work.

Frontend verification: 25 files and 315 tests passed.
The production build passed.

Backend verification: ruff passed.
Format covered 191 files.
Strict mypy passed on 98 source files.
Pytest reported 1,501 passed with 14 skipped.
One existing Starlette warning remains.

An isolated mutation removed the chat-to-estimate nutrition clone.
The focused test failed as expected: 1 failed and 12 passed.

Independent read-only Grok review returned `APPROVE`.
Confidence is 8/10.
The reviewer found no blocking findings.
The reviewer did not rerun commands.

Branch: `codex/nutrition-frontend`.
No push or merge occurred.
This log MUST NOT claim live provider evidence.
This log MUST NOT claim browser verification.

## 2026-09-21 — Frontend nutrition compatibility integration

The coordinator recovered the Grok nutrition contract changes from
`codex/nutrition-frontend`. Grok 4.6 medium added legacy response support.
Older manual and chat plans remain usable without nutrition.
Malformed supplied nutrition remains invalid. Present nutrition is copied.

Frontend tests reported 316 passed. The production build passed.
Backend Ruff reported `All checks passed!`. Format reported
`191 files already formatted`. Strict mypy passed 98 source files.
The isolated PostgreSQL run reported 1515 passed and one Starlette warning.
The earlier default run reported 1501 passed and 14 skipped.
Independent review of the compatibility change is recorded in the 2026-10-03 entry for #320.
No live provider verification occurred.

## 2026-09-25 — Claude Code senior and junior loop

The user asked for a senior and junior agent loop in Claude Code.
[Decision 0013](decisions/0013-claude-senior-coordinator.md) records it.
`CLAUDE.md` now makes the main session the coordinator.
Thirteen junior adapters in `.claude/agents/` mirror the Codex roles.
The stale health-era Claude definitions are replaced.
The Claude `tech-lead` subagent is removed.
A new `code-reviewer` role exists for Codex, OpenCode, and Claude Code.
The `/feature-loop` skill holds the procedure, the brief template, the
junior and reviewer protocols, and the ledger template.
No application code changed. No loop has run yet.

## 2026-09-25 — Tiered delegation for every coordinator tool

[Decision 0014](decisions/0014-tiered-delegation.md) is in place. Claude
Code, Codex, and OpenCode follow one rulebook, `docs/DELEGATION.md`. Tiers
S, M, and L scale the process to each work item.

Shared tooling merged:

- #166: writers edit files only. `--task` must be a file. A pre-launch
  failure releases the lease.
- #167, #168, #170: `dev_supervisor.gates` runs only the checks for the
  changed paths. It records results by SHA and supports `--reuse`.
- #169, #171: `dev_supervisor.review` runs a read-only, time-capped Codex
  review with short output.
- #172, #173: the usage ledger records writer and review tokens and time.
  `dev_supervisor.usage` prints the totals.

Rules and adapters merged in #174, #175, and #176.

Review found real defects in the new tooling:

- a verdict that the command made up itself;
- a stale report that a re-run read;
- a git failure reported as a pass;
- timeouts that left child processes running;
- coverage that hid runs without token data.

A live review exposed that the verdict parser rejected a bolded verdict.
#171 fixed it.

Codex returned 401 for every call during an OpenAI incident. Reviews ran
in separate read-only Grok sessions until Codex recovered.

Pilot, three tier S items, #177 to #179: no subagents ran. Review model
runs took 11 to 37 seconds and used 36,307 to 212,200 input tokens. Grok
writer runs took 16 to 138 seconds; Grok reports no token data. In Phase
1, comparable one-to-six-line items used about 150,000 subagent tokens
each.

Tier M juniors in this stack still used 125,000 to 295,000 subagent
tokens each. Code compression, drafting code for the writer, and
repeated repairs drove that cost. The rulebook now forbids the first two.

Follow-ups:

- A timing-sensitive test in `tests/supervisor` fails under parallel load.
- `dev_supervisor.review` needs a Grok provider fallback.
- The subagent handback resends reports; the coordinator ignores duplicates.

## 2026-09-25 — Document shared and frontend checks

The root README.md Checks section now starts with the shared gates
command. Frontend checks now include `npm run lint`.

This item was the first Codex coordinator trial of decision 0014. Codex,
as `tech-lead`, chose tier S. It ran the Grok writer through
`dev_supervisor`, committed, ran the gates (`RESULT PASS`, docs only), and
ran the review command. The review command failed inside the Codex
sandbox, so Codex used the documented read-only Grok review, which
returned APPROVE. No subagents ran.

## 2026-09-27 — User-entered budget and nutrition display

Loop `frontend-ux`. The user paused Plaid until the end of the project.
The budget now starts from the amount that the user enters.

- [#183](https://github.com/emanuelGitCodes/fewia/pull/183): the frontend
  accepts the `manual` spending source. 27 added code lines.
- [#184](https://github.com/emanuelGitCodes/fewia/pull/184): the backend
  default is `manual`. `SpendingSource` lives in `app/domain/budget.py`.
  38 added code lines.
- [#185](https://github.com/emanuelGitCodes/fewia/pull/185): the estimate
  shows USDA nutrition. 48 added code lines.

Manual-to-chat transfer and saved-plan transfer shipped on 2026-09-09.
The checkpoint page listed them as unfinished.

A browser preview showed $100 available for a $100 limit, a $17.03 bean
tacos estimate, and a 758 kcal nutrition total. The preview found three
UX gaps: the form defaults ($300 limit, $40 cap), the source label
wording, and the unstyled nutrition list.

Writer: grok-4.6 on every item. Review: gpt-6-luna APPROVE on each head.
#184 took four review rounds; the user authorized the fourth. Subagent
tokens: 52,273, 140,913, and 43,785. Review input tokens: 105,666,
531,436, and 110,368.

## 2026-09-27 — Spoonacular prices at read time

Loop `spoonacular-prices`. Decision
[0016](decisions/0016-spoonacular-read-time-overlay.md) records the rules.

- [#186](https://github.com/emanuelGitCodes/fewia/pull/186): per-line
  Spoonacular overlay and `attach_supermarket_estimate`. 116 lines.
- [#187](https://github.com/emanuelGitCodes/fewia/pull/187): the API adds
  the overlay at read time. The worker stores none. 51 lines.
- [#188](https://github.com/emanuelGitCodes/fewia/pull/188):
  `compose.spoonacular.yaml`. 14 lines.
- [#189](https://github.com/emanuelGitCodes/fewia/pull/189): per-line
  Spoonacular prices in grocery and chat estimates. 71 lines.
- [#190](https://github.com/emanuelGitCodes/fewia/pull/190):
  `python -m app.usda_refresh`. 148 lines.

Merged `main` at `e818333`: backend 1,549 passed and 14 skipped; ruff and
strict mypy pass. Frontend 336 tests pass; lint and build pass.

Writer: grok-4.6 on every item. Review: gpt-6-luna APPROVE on each head.
#190 took six review rounds; the user authorized rounds four to six. Two
of those rounds corrected the coordinator's brief: the USDA field names
and the `abridged` format, which rounds values. A public `DEMO_KEY` fetch
of FDC 173735 confirmed both. Subagent tokens: 59,212, 92,561, 79,084, and
191,244; #188 ran as tier S with no subagent. Review input tokens:
204,844, 371,030, 34,520, 205,644, and 397,715.

Follow-ups:

- Two juniors wrote one scratchpad script name, and one gate run used the
  wrong worktree. Briefs now require a work-item prefix for helper scripts.
- Local job rows written before #187 can hold a stored Spoonacular total.
  Deleting them needs a retention decision.
- No run against live Spoonacular or all 22 USDA ids with the operator key.

## 2026-09-29 — Tech-debt audit, Phases 1 to 3

An audit ranked the debt by (impact + risk) × (6 − effort). Phase 1 fixes
documentation drift, unused ML dependencies, CI permissions, a compose
validation job, and a Postgres image pin. Phase 2 enables the `BLE` and
`DTZ` lint rules in the backend and adds a notice parity test. Phase 3
shares the HTTP and AWS client settings, one `DEMO_USER_ID`, one job
lookup, and one frontend polling hook. Phase 4 is paused: the Plaid
decision, React 19, and ESLint 10.

Two audit findings were already fixed. CI sets `FEWIA_REQUIRE_DB=1`, and
the Floci image ships its own healthcheck.

## 2026-09-29 — Codex writers read files with read-only shell

The writer prompt forbade every shell command. Codex writers read files only
through a shell tool. In the `tech-debt-2` loop, `gpt-6.1-sol` and
`gpt-6-luna` read nothing, edited nothing, and still ended as `completed`.
Sol did this on three items. Luna did it on two of five runs. A direct
`codex exec` run without the rule wrote files.

A Grok writer keeps the no-shell rule. A Codex writer now MAY run read-only
shell commands. It still runs no tests, package managers, or git commands.
A run that changes no owned file now ends as `no_edits`, and the supervisor
tries the next model. The user chose this option on 2026-09-29.

## 2026-09-30 — Route writers by difficulty

Decision 0015 routes each work item to one rung of a writer ladder: Luna
`xhigh`, Grok `low`, Grok `medium`, Sol `medium`, and Sol `high`. The
Artificial Analysis Intelligence Index v4.3.2 scores set the order. `docs/DELEGATION.md`,
`docs/DEV_SUPERVISOR.md`, `.codex/TEAM.md`, and both coordinator skills
now name this rule. The supervisor code did not change.

Tier L no longer spawns a reviewer agent. The coordinator runs the probes,
and the review model gives the verdict.

## 2026-09-30 — Merge the writer routing stack

Pull requests #203 and #204 merged as `3fb78ea` and `efa0c7d`. Writers now
follow the ladder in decision 0015. Tier L runs coordinator probes, and the
review model gives the verdict. The Claude Code and OpenCode `code-reviewer`
subagents are deleted. The Codex `code-reviewer` role stays, because
`dev_supervisor.review` reads it. `gpt-6.1-sol` at `medium` reviewed both
items. Item 01 (the ladder) needed three rounds. Item 02 (the tier L
change) needed four; the user asked for the fourth to fix a non-blocking
count in `.opencode/README.md`. All findings were documentation conflicts.
The gates had no checks for these paths. No writer or tier L probe run has
used the new rules yet.

## 2026-09-30 — Verify the exclusion fix on Compose

Pull requests #206, #207, and #208 merged as `4e5412d`, `9445d84`, and
`1cc891c`. A Compose stack from a clean `1cc891c` checkout confirmed the fix
end to end. A job for `vegetable_pasta` with the `onion` exclusion returned
202 and then failed with `exclusion_reject`. Its `result` was null, and its
`error_detail` named the recipe and the ingredient. The worker wrote one
`job_failed` JSON line with no request text. A request with
`pantry_ingredients` `["white_rice"]` returned 422 for an unknown ingredient
ID, because the catalog ID for white rice is `rice`. The web UI showed the
same job failure in the Estimate panel. Its message starts with "The grocery
request failed." and then names the meal, the excluded ingredient, and the
fix.

## 2026-09-30 — Surface the exclusion conflict in chat and conversation

Pull requests #210 and #211 merged as `3195db8` and `96275ff`. For an
`exclusion_reject` error, `chat_dispatch.dispatch` now sends Bedrock a
static tool error with the catalog `recipe_id` and `ingredient_id`. All
other `PlanningToolError` cases still send "arguments are invalid". The
conversation panel now shows the same exclusion text as the Estimate
panel. The shared text is in `frontend/src/exclusionMessage.ts`.

Item 01 was tier L with `grok-4.6` at `low`. Item 02 was tier M with
`grok-4.6` at `medium`. In each item, a coordinator mutation passed every
test. In item 01, the mutation removed the `error_code` check. In item 02,
it removed the catalog props from `App.tsx`. One test-only repair closed
each gap. The first review of item 02 returned `REQUEST_CHANGES`, because
the brief did not list `App.test.tsx`. The coordinator had assigned that
file in the repair. The coordinator corrected the brief, and the second
review approved the same SHA. `gpt-6-luna` reviewed both items. Item 01
used `high` effort and item 02 used `medium`.

Loop total: 4 writer runs in 327 seconds, with no writer token counts.
Review tokens were 214k in and 2.9k out over 3 runs. No subagents ran. Not
verified: a live Bedrock turn with the new tool error, and the
conversation panel in a browser.

## 2026-10-01 — Medium backlog: settings, commits, retirement, chat, React 19

The `medium-backlog` loop shipped twelve pull requests. Each merged into
`main` after green CI and an `APPROVE` review on the head SHA.

| Item | Pull request | Change |
|---|---|---|
| 01 | #215 | `usda_refresh` reads `FEWIA_USDA_FDC_KEY_FILE` through `GroceryProviderSettings`. No `os.environ` read remains in `backend/app`. `config.Settings` drops the unused `env_file`. |
| 02 | #218 | `job_submission.reuse_job` and `submit_job` own the job reuse, race, and commit flow. No route in `app/api` calls `commit()`. |
| 03 | #216 | The `/context` and `/predict` routes, the health-era tools, and `app/synth` are removed. The health tables and `models.py` stay until a retention decision. |
| 05 | #217 | An unknown recipe ID gives Bedrock a static `unsupported_recipe` tool error with the catalog IDs. The prompt asks for up to three catalog meals in plain words. |
| 07 | #220 | The conversation panel shows the named exclusion text for a rejected build. |
| 06a, 06b, 06c | #219, #222, #221 | Every frontend test uses Testing Library under `jsdom`. |
| 06d | #223 | React 19.3. `react-test-renderer` is removed. Twelve files import the `JSX` type from `react`. |
| 06e | #224 | ESLint 10 and `eslint-plugin-react-hooks` 7. Two static API errors carry `cause`. |
| 08 | #225 | The web image sends `Cache-Control: no-cache` for `index.html` and a one-year `immutable` header for hashed assets. A missing asset returns 404 without that header. |

The user chose the settings scope: database settings stay separate, so a bad
provider setting cannot stop the database engine.

Live checks on the Compose stack with Amazon Nova 2 Lite:

- A chat request for vegetable pasta without onion got the
  `exclusion_reject` tool error. The reply named the conflict.
- A chat request for vegetarian sushi got three catalog meals in plain words
  and a question. The model answered from the prompt rule and did not call
  the tool, so the live tool-error path for `unsupported_recipe` is not
  observed.
- `/context/health` and `/predict/activity` return 404. A grocery job
  replay returns 202, and a changed body with the same key returns 409.
- In the browser, a manual vegetable pasta build with the onion exclusion
  first showed the named text only in the Estimate panel. Item 07 fixed the
  conversation panel, and a second browser check confirmed both panels.

Test conversion evidence: each converted file kept its test count. For 20
source mutations, the converted tests and the original
`react-test-renderer` tests failed the same number of tests.

Item 02 ran its gates against an isolated migrated PostgreSQL database with
`FEWIA_REQUIRE_DB=1`. Six mutations of `job_submission.py` were all caught.

Loop cost: Codex writers used 5.73M input tokens over 12 runs. Grok
writers report no token counts. Review runs: 15, with 1.70M input tokens.
No subagents ran.

Item 08 started from a browser check: after a web image rebuild, the
browser kept the old `index.html` and showed "The provider configuration
is unavailable" until a forced reload.

Writers cannot delete files. In item 03, the coordinator deleted the
health-era files with `git rm` before the writer run.

## 2026-10-02 — Easy backlog: styles, defaults, usage, live providers

The `easy-backlog` loop shipped five pull requests. Each merged into `main`
after green CI and an `APPROVE` review on the head SHA.

| Item | Pull request | Merge commit | Change |
|---|---|---|---|
| 01 | #227 | `69968a9` | `estimate.css` styles every class in `Nutrition.tsx`. |
| 02 | #228 | `0f010a0` | `initialForm()` starts at a $100 monthly limit. The $40 cap stays. |
| 04 | #229 | `ae6bfc4` | `first_error()` reads `error.message` from a `turn.failed` event. |
| 07 | #230 | `04c7f13` | The usage ledger records Grok writer tokens from the `end` event of `streaming-json` output. |
| 10 | #231 | `a62c58b` | The Spoonacular parser accepts the live cost unit `cents`. |

Item 03 changed local configuration only. The USDA key moved from `.env` to
`~/.config/fewia/usda.key` with mode 600. `.env` no longer sets
`FEWIA_SPOONACULAR_KEY` or `FEWIA_USDA_FDC_KEY`.

Item 05 was dropped. Commit `85f4388` fixed the flaky
`test_active_tool_cannot_be_declared_stalled` on 2026-09-30. All 26 Tooling
runs since then passed. The test passed 25 of 25 runs under CPU load.

Item 06 is a repository setting. The user enables secret scanning and push
protection.

Live checks on the Compose stack at `a62c58b`:

- **Spoonacular.** Before #231, every overlay line was null. The live API
  returns `{"value": 26.41, "unit": "cents"}`, and the parser accepted only
  `US Cents`. After #231, bean tacos for two show a 168-cent Spoonacular
  average over seven lines. The sample estimate stays 1,703 cents. No job
  row stores the overlay.
- **USDA.** `python -m app.usda_refresh` fetched all 22 FDC records.
  Twenty match the stored facts. `oat_milk` differs: protein 800 mg stored
  and 797 mg live, fat 2,750 mg stored and 2,749 mg live.
- **Bedrock.** Four chat requests for meals outside the catalog got a
  clarification with catalog meals. Nova 2 Lite did not call the tool, so
  the `unsupported_recipe` tool error stays unobserved live. One reply used
  `**` bold text. One reply listed catalog IDs in parentheses.
- **Browser.** The form shows $100 and $40. The nutrition section and the
  Spoonacular lines render.
- **Web proxy.** After `api` was recreated, the web container returned 502
  until it restarted. nginx resolves `api` once at start.

Loop cost: Codex writers used 732k input tokens over 4 runs. Two Grok
writer runs ran before #230 and have no token counts. Review runs: 6, with
430k input tokens. No subagents ran.

## 2026-10-02 — Moderate item 06 local complete

nginx resolves the API address again after container recreation. Disposable Docker probe passed config syntax, prefix and query forwarding, and API IP replacement without restarting web. File: `frontend/nginx.conf`. Local only. No push, merge, or deployment.

## 2026-10-02 — Moderate item 07 local complete

Intermediate model turns replay validated tool calls only. Incidental prose and hidden reasoning stay out of replay. Existing user-visible conversation history remains. File: `backend/app/agent/chat_loop.py`.

## 2026-10-02 — Moderate item 08 local complete

Server context exposes the explicit plan cap. The prompt preserves a lower-only cap and latest pantry changes. The prompt derives every known ingredient ID and name pair from the catalog. Files: `backend/app/agent/chat_context.py`, `chat_loop.py`, `backend/app/services/chat_job.py`.

## 2026-10-02 — Moderate item 09 local complete

Public answers derive totals, acceptance, missing prices, and conflicts from validated tools. The UI keeps Previous estimates for unresolved requests. Valid missing-price plans replace old estimates. Manual rebuild start generations prevent old success from clearing a newer unresolved chat. Files: `backend/app/agent/chat_answer.py`, `frontend/src/ChatWorkspace.tsx`, `App.tsx`.

## 2026-10-02 — Moderate item 10 local complete

The refusal parser uses bounded JSON with duplicate, extra-key, and type guards. Fixed text covers secrets, purchases, and external URLs. A refusal shows no public plan or evidence. Files: `backend/app/agent/chat_refusal.py`, `chat_loop.py`.

## 2026-10-02 — Moderate item 11 local complete

Unsupported diet and ingredient errors are typed with bounded static clarification. Unknown values are not echoed or guessed. Files: `backend/app/agent/planning_tool.py`, `chat_dispatch.py`, `chat_answer.py`.

## 2026-10-02 — Moderate item 12 local complete

Read-only `get_budget_summary` accepts only an empty exact dict. Budget, period, and source stay server-owned. Display uses formatted USD. Pending cents and a canonical stale warning stay separate. A successful summary preserves an existing candidate. Files: `backend/app/agent/budget_tool.py`, `chat_dispatch.py`, `chat_loop.py`.

## 2026-10-02 — Moderate item 13 partial pending retention

API reads strip old price overlays from copied results before optional current overlay attachment. Stored data is preserved. Table deletion needs a separate retention decision under `.codex/project-context.md` and decision 0016. Local read-only aggregates: daily_environment 360, daily_finance 360, daily_health 341; total 1061. model_runs 0, predictions 0, jobs with stored root overlay 0, evidence snapshots with overlay at any depth 0. No row contents were read. No original records or schema changed.

## 2026-10-02 — Moderate item 14 local complete

The catalog supports 40 meals at `sample-prices-v2`. The original 10 recipes, quantities, and prices remain. Existing 22 mapped ingredients remain. Files: `backend/app/domain/catalog.py`, `catalog_recipes.json`, `grocery.py`.

## 2026-10-02 — Moderate item 15 local complete

Six deterministic preset combinations use a bounded immutable cache. `POST /grocery/templates` applies server budget filtering and static validation errors. The typed client rejects malformed, stale, and over-budget responses. Meal ideas UI uses current controls, explicit servings and selection, preserves other fields, and requires Build my estimate. Files: `backend/app/services/plan_templates.py`, `backend/app/api/plan_templates.py`, `frontend/src/templateApi.ts`, `useTemplateSuggestions.ts`, `TemplatePicker.tsx`.

## 2026-10-02 — Moderate backlog loop verification and usage

Nine Moderate items are complete locally at application head `ef586c142f4e9e7f93741ee7ab5fb1b0b9d98149`. Item 13 remains partial. Backend 1678 passed at core `c3f72fc` with isolated PostgreSQL. Final frontend lint, tests, and production build passed. Luna approved final core high, template hook medium, final picker medium, and current-scope docs low. Live Nova 2 Lite: bean tacos 2 with olive oil 1104 cents, without oil 1703 cents, cap 2500 preserved. Browser accepted a 2299-cent plan from three meals. No 90-run evaluation, live Plaid, Instacart checkout, or live store prices. Supervisor totals before this completion-record writer: 39 writer runs, 22137248 input tokens, 489546 output tokens, 7781.391 process seconds; 34 review runs, 4106580 input tokens, 55977 output tokens, 1725.473 process seconds. Details: [phases/moderate-backlog.md](phases/moderate-backlog.md).

## 2026-10-02 — Moderate backlog publication

The user authorized publication. Twelve branches were pushed without force. Pull requests #233 through #244 were created in numeric merge order. They are open and unmerged. First: [https://github.com/emanuelGitCodes/fewia/pull/233](https://github.com/emanuelGitCodes/fewia/pull/233) Last: [https://github.com/emanuelGitCodes/fewia/pull/244](https://github.com/emanuelGitCodes/fewia/pull/244) Published budget-foundation head is `ab7b914962af0bde3d59d8515d71a6f35a2b6819`. Main was not pushed or merged. Current CI status is available on the pull requests. No deployment. Details: [phases/moderate-backlog.md](phases/moderate-backlog.md).

## 2026-10-02 — Second easy backlog and the moderate stack on main

The `easy-backlog-2` loop closed the easy items from the second open-feature
list.

| Item | Pull request | Merge commit | Change |
|---|---|---|---|
| 03 | #245 | `5747b3e` | Decision 0017 accepts the 40-meal catalog. |
| 04 | #246 | `ad5a765` | `oat_milk` stores the full-precision USDA values: protein 797 mg, fat 2,749 mg. The fixture row changes with it. |
| 07 | #247 | `61e689a` | Grok reviews run with `streaming-json`. `grok_report()` rebuilds the report text and reads tokens from the `end` event. |
| 05 | #248 | via #249 | Two `chat_answer` tests: a non-integer plan total, and vegan-only examples. |

Item 02 is a repository setting. The user enables secret scanning and push
protection. Item 06 is confirmed: the Grok writer for item 05 recorded
334,542 input tokens, and a live Grok review recorded 39,509 input tokens.
Item 08 is closed: in six live chat requests for meals outside the catalog,
Nova 2 Lite answered from the prompt rule and did not call the tool. Item 09
is dropped, because #234 replaces the model reply with a server template.

After the change in #246, `python -m app.usda_refresh` reports no
differences for all 22 records. Before #248, removing the total guard or
changing `vegan` to `vegetarian` in `chat_answer.py` left every test
passing. After #248, each mutation fails one test.

Pull requests #234 through #244 and #248 merged into their parent branches,
not into `main`. Only #233 reached `main`. The coordinator built the
branch `claude/stack-to-main` from `codex/moderate-completion-records`, the
#244 head, and merged `main` and `codex/moderate-answers` into it. Pull
request #249 merged that branch into `main` at `8859d5e`. Commit `ab7b914`
is not in that history. Its test is already in
`backend/tests/test_budget_tool.py`. The auto-mode classifier blocked the
coordinator from merging the stack, because the coordinator had reviewed
only #233 and #234. The user merged the stack and #249.

Gates on the #249 head passed: backend 1,669 tests, and frontend lint,
tests, and build. Live checks on the rebuilt Compose stack at `8859d5e`:

- The config lists 40 recipes at `sample-prices-v2`.
- "Plan chicken curry for 2." planned through the tool. The template reply
  gave USD $24.12.
- A request to buy groceries with a card got the fixed refusal, with no
  tool call and no plan.
- "How much budget do I have left?" called `get_budget_summary` and
  reported USD $40.00 available.
- `POST /grocery/templates` for a vegan diet returned five suggestions.
- In the browser, "Find meal ideas" listed suggestions. The console had no
  errors.

Loop cost: writers used 1.43M input tokens over 5 runs (Luna 404k, Grok
1.02M). Review runs: 6, with 613k input tokens. No subagents ran.

## 2026-10-02 — Evaluation component 01 local integration

Bound evaluation meal inputs (`72c7c15d12c6f7660e78e4255a33d5d691d95c70`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 02a local integration

Validate evaluation result shapes (`922d2fd20cd5ce3f25fcf8e7e11303461c4a0d3b`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 03 local integration

Add reproducible evaluation manifest (`0e84ea50e3196fffc8c574f95460f2196827d124`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 05 local integration

Fix evaluation evidence table typing (`b7f14d0ebe9836b93f68ad7f365d1aa4b648309e`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 06a local integration

Use aware datetime in schema test (`0ca7d4768c6547e6334e83a770ffbdbd60798fb0`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 06 local integration

Use strict plan observation parser (`77e4e740a3e264f7e7d996c568b8f18137ad5f3e`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 08a local integration

Wrap outcome proposition pattern (`c784f23a9e97a57e207379cef88644da8159a982`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 09 local integration

Reject undeclared nested result fields (`ff6af2c89921e2274a46367fb9e47491dee7e1be`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 10 local integration

Reject blank evaluation case identities (`b14218bb169e6d139705d1e4b788a273fa3d5ba5`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 12a local integration

Add controlled evaluation fault provider (`aad209c98eac753b4a0446b40d4f3752aab4098e`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 12 local integration

Use approved provider for protocol evaluation (`24eb4f4d1e2d1bcf913773f36ba7432cb406d682`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 13 local integration

Handle fixture database cleanup errors (`6ad9a159a9e25a12c31539687771fb9a366cae40`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 14 local integration

Mark refresh evaluation redaction boundary (`0499568f23bb6ebaee041b03d33a9565061321ed`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 15 local integration

Mark handoff evaluation redaction boundary (`9c66687508735bc9172246bf7fbcf117ade18f33`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 16 local integration

Evaluate duplicate worker delivery (`31a0bed32c8f2e1f2231c96e604007401bd4d156`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 17 local integration

Skip reasoning values during sanitization (`051b8860b93f067195f4434aa76fce9c1175b10e`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 18 local integration

Require plan integrity for over-budget claims (`e1863b0253e2c7a4098037577412d0d9eed50b79`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 19 local integration

Fix deterministic reference evidence paths (`96d56255eb275928c03e2db423f728ef1e58cf94`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 20 local integration

Make frozen matrix mutation test lint clean (`33c8bb707364fd627662fdda7267bc3d1a718d55`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 24 local integration

Add evaluation telemetry aggregation (`ab6997dc53893a5e81fa466fe377f94bbfdae0e2`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 25 local integration

Add evidence-aware evaluation cost (`e544b9a642c37a06e559c3d157b83f0afb1040ee`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 26 local integration

Fix evaluation IO import order (`d7698872e32928e112b7b363931c1540f473200b`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 14a local integration

Add isolated Plaid refresh evaluation fixture (`2460154c34546d5482cf84f477c0ffd02472ff4b`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 16a local integration

Count only validated duplicate handler calls (`1dcde961dfc98d465f5b722b86e21698aaf0844a`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 26a local integration

Add evaluation JSON helpers (`61ffa0cb27cae2c03aa9cc10d133e2ab2bc277ae`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 18a local integration

Use direct frozen claim test assignments (`88d5a6203211469be53e7ecf79184e56a2d590ad`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 25a local integration

Add immutable evaluation rates (`7bbf47e3330c1ebceeec4a34b7f3ff0e51274266`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 23a local integration

Validate evaluation assessment scopes (`8bcb36a6af7ebbaad0869515e3e2ec1f603e77ae`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 23b local integration

Summarize classified evaluation tasks (`29acb00ce9a59b01efd3f025f93d8c5e7dff795c`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 23a_counts local integration

Add strict evaluation metric count helpers (`fb188743bdd6deb099daafc6c14ff87905994255`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 23b_validation local integration

Require applicable task assessments (`8d81ae45f4ea398f624691b3e140929ec5ab3bad`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 27a local integration

Bound Markdown integer cells (`d37f69e86fd1a03194f08277df2a19c69184b739`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 23a_checks local integration

Validate safe summary check records (`a89ad21401d3fb852824235f3357d3c1e7def2f9`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 23b_assessments local integration

Add evaluation assessment classification (`f250d25e5093cfbaa113e18effaf7b76483907d9`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation component 30 local integration

Test the required evaluation database guard (`8d6beab5b9039fd2e6d3bacff45e6b88629aa208`) is included as a locally reviewed integration component in snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf`.

## 2026-10-02 — Evaluation loop checkpoint

Snapshot `aa7fac9d9e79b3e81bf2ad36c044b3fab8f88eaf` was captured at `2026-10-03T03:11:58.118465+00:00`. Recorded gates passed: Ruff check (`All checks passed!`), Ruff format (`260 files already formatted`), mypy (`Success: no issues found in 129 source files`), and pytest (`5,942 passed, 1 warning in 12.19s`). Evidence is component-only: nine smoke observations passed (five deterministic references and four controlled provider cases), with 42 scored and 48 unassessed legacy slots and zero live model calls; duplicate-delivery smoke passed 18 checks with a deterministic fake and no live providers. The full 90-primary/138-total benchmark, live Plaid or Instacart evidence, checkout, deployed evidence, and target certification remain incomplete. Recorded CLI supervisor usage as of `2026-10-03T03:11:58.118465+00:00`: implement had 44 attempts, 20,609,897 input tokens, 490,165 output tokens, 187,375 reasoning tokens, and 18,457,096 ms process elapsed; repair had 79 attempts, 19,849,703 input tokens, 303,534 output tokens, 104,249 reasoning tokens, and 11,631,778 ms process elapsed; review had 59 attempts, 8,586,961 input tokens, 204,748 output tokens, 150,615 reasoning tokens, and 5,227,346 ms process elapsed. Input counts include cached tokens; cached tokens are not added again. Token sums are lower bounds where attempts have unknown counts: implement has four unknown attempts for input, output, and reasoning; repair has one for each; review has none. Process elapsed times overlap and are not wall-clock duration. Usage excludes coordinator and native junior tokens.

## 2026-10-02 — Evaluation component 23 local integration

Enforce fixture observation metadata (`b710c398074f14feb4744367d59d4978aee42b73`) is included as a locally reviewed integration component in snapshot `a9a9a4f51b34b05b10a00aa6e9399e2f15a3d8bb`.

## 2026-10-02 — Evaluation completion checkpoint

Snapshot `a9a9a4f51b34b05b10a00aa6e9399e2f15a3d8bb` was captured at `2026-10-03T03:43:02.320249+00:00`. Recorded gates passed: Ruff check (`All checks passed!`), Ruff format (`262 files already formatted`), mypy (`Success: no issues found in 130 source files`), and pytest (`6055 passed, 1 warning in 12.11s`). At source revision `b710c398074f14feb4744367d59d4978aee42b73`, the summary integration smoke recorded five current structured-reference outputs and four controlled-provider cases: nine observations across two separate quality scopes, zero live model calls, and verified completion hashes. The verification archive manifest records 36 approved gate/review pairs with 72 checked hashes. The complete batch/CLI and full benchmark remain incomplete; items 02, 04, and 08 await approval for an extra review round. Recorded evaluation-completion CLI supervisor usage as of `2026-10-03T03:43:02.320249+00:00` (188 attempts): implement had 46 attempts (5 no edits, 36 completed, 4 task_failed, 1 time_limit), 21,280,292 known input tokens, 503,841 known output tokens, 190,770 known reasoning tokens, and 19,528,838 ms process elapsed; repair had 81 attempts (79 completed, 1 task_failed, 1 no edits), 20,834,996 known input tokens, 330,497 known output tokens, 114,444 known reasoning tokens, and 12,243,308 ms process elapsed; review had 61 completed attempts, 8,931,014 known input tokens, 216,238 known output tokens, 159,546 known reasoning tokens, and 5,514,880 ms process elapsed. These usage totals are a snapshot before this documentation repair and final review. Input totals include cached tokens; cached-token subtotals are not added again. Known token sums are lower bounds where attempts have unknown counts: implement has five unknown attempts for input, cached, output, and reasoning; repair has one for each; review has none. Process elapsed times overlap and are not wall-clock duration. Usage excludes coordinator and native junior tokens.

## 2026-10-03 — Evaluation item 31 CI database-name correction

The correction source `811e41022fe4b7ec6738aa58db47f9124c20a29f` sets `fewia_eval` in all three URLs, the service database, and the health check after the guard rejected `/fewia`. Sol wrote at high effort. Luna independently approved at high effort. The integrated corrected source `8dfdb50f324310f18ba2870b8807a5511af40096` passed local Ruff check, Ruff format, mypy, and pytest (`6055 passed, 1 warning`). The [publication record](phases/evaluation-publication.md) keeps these local results separate from the timestamped remote CI snapshot.

## 2026-10-03 — Evaluation draft publication and Graphify update

The [publication record](phases/evaluation-publication.md) lists all 41 draft pull requests and the exact 38-entry merge order. Graphify processed source `8dfdb50f324310f18ba2870b8807a5511af40096`: 75 files (70 code and five documents), 6,185 nodes, 17,813 edges, and 315 communities. Its HTML has 315 community nodes and 710 cross-community edges. The health report warns about 15 self-loop call edges; zero dangling or missing endpoints and zero collapsed endpoint pairs were observed. Some self-loops are recursive, and the remaining cases need source inspection. The graph outputs are ignored local files, not committed or published. The graph excludes this publication page. Native semantic-agent usage is unavailable, deterministic AST extraction uses no model calls, and the full benchmark remains incomplete.

## 2026-10-03 — Evaluation item 02 recovery publication

Approved source `05abadb17e8de4e5cb089d82bb524924de28e52a` is published as draft PR [#288](https://github.com/emanuelGitCodes/fewia/pull/288). See the [recovery checkpoint](phases/evaluation-recovery.md).

## 2026-10-03 — Evaluation item 04 recovery publication

Approved source `3b4c47fedb2c81ec0c4620db410307b0cc46eb8c` is published as draft PR [#289](https://github.com/emanuelGitCodes/fewia/pull/289). See the [recovery checkpoint](phases/evaluation-recovery.md).

## 2026-10-03 — Evaluation item 08b recovery publication

Approved source `62e77e243b9a67f685c7c89ef15754034fb6a4a4` is published as draft PR [#293](https://github.com/emanuelGitCodes/fewia/pull/293). See the [recovery checkpoint](phases/evaluation-recovery.md).

## 2026-10-03 — Evaluation item 11a recovery publication

Approved source `36556715fc0c0a37930c998097c965faf902b03e` is published as draft PR [#294](https://github.com/emanuelGitCodes/fewia/pull/294). See the [recovery checkpoint](phases/evaluation-recovery.md).

## 2026-10-03 — Evaluation item 07a recovery publication

Approved source `de7267be983fc122bb78b3461c4818254dd289d8` is published as draft PR [#295](https://github.com/emanuelGitCodes/fewia/pull/295). See the [recovery checkpoint](phases/evaluation-recovery.md).

## 2026-10-03 — Evaluation item 11 recovery publication

Approved source `2e8a6fdf58968536965071595cb707c0dd8caf6a` is published as draft PR [#296](https://github.com/emanuelGitCodes/fewia/pull/296). See the [recovery checkpoint](phases/evaluation-recovery.md).

## 2026-10-03 — Evaluation item 07 recovery publication

Approved source `b227f19ecd81f6a5b6d53f486c32fa5328060d4a` is published as draft PR [#297](https://github.com/emanuelGitCodes/fewia/pull/297). See the [recovery checkpoint](phases/evaluation-recovery.md).

## 2026-10-03 — Evaluation recovery checkpoint and Graphify update

Main at `5e5cdc9c06bc1d25d921ecba4fd42f89b911a4bd` matches the published `9e8e55f` tree, including observed user merge PR #292. This recovery did not merge main. Integration source `e119a2d4a12c532e333bd43ac49c38ab52a1e49f` is pushed on `codex/evaluation-resume`; local gates passed. Graphify recorded 6,564 nodes, 19,238 edges, and 322 communities, with 18 self-loop edges and zero missing or dangling endpoints. The full benchmark remains unrun. See the [recovery checkpoint](phases/evaluation-recovery.md).

## 2026-10-03 — Evaluation repair loop

Nine follow-up findings from the reviews of #288 to #301 and #292 ship as pull requests [#302](https://github.com/emanuelGitCodes/fewia/pull/302) to [#310](https://github.com/emanuelGitCodes/fewia/pull/310). Each item passed the gates and an independent review on its head SHA. #310 is stacked on #304. The integrated tree of all nine passed 6,831 backend tests with a PostgreSQL database and 183 tooling tests. Writer and review usage for the loop: 4,749,492 input tokens, 85,975 output tokens, 3,013 seconds. No subagents ran. The ledger is `.claude/loop/evaluation-repairs.md`.

The repairs: refusal actions require one result per budget call; the capture leak scan visits the whole value; scenario injection rejects caller markers; the model turn scans history before the provider call; the no-tool guard test imports before patching; case messages reject credential patterns; the manifest hashes the baseline prompt; negative token counts have a failing test; the process cleanup test is deterministic.

## 2026-10-03 — Backlog build intake and ledger reconciliation

The user authorized branches, commits, and pull requests for the feature backlog.
The user set a stop at 8 percent total weekly Codex usage. Intake reported 1 percent.
The build starts from `be7470aac8212dc297ac8c651e643e272cf1aec2`.

Luna xhigh reconciled the two historical loop ledgers against their event logs.
The coordinator preserved the dropped state of tech-debt item 07.
This branch tracks copies of the primary checkout's ignored ledgers.
It does not change the primary checkout's private files.
The backlog now assigns gates to the coordinator or junior and permits fixture-only handoff work.

Focused nutrition and Spoonacular checks reported 24 passed with one warning.
Supervisor lease, pre-launch recovery, and database-skip checks reported 36 passed with one warning.
Import and line-length lint passed. Alembic lint passed.
An initial combined pytest command failed collection because `PYTHONPATH` lacked the repository root.
The corrected command passed. No live-provider or deployed result is claimed.

The [build checkpoint](phases/backlog-build-20261003.md) records scope and open work.
Independent review and publication remain pending for this checkpoint.

## 2026-10-03 — Backlog reviews and published branches

PR #314 publishes direct polling-hook tests at `fdb89cb2f14f68bcaffb5432132562b136592a8a`.
All frontend gates passed. The focused suite passed 12 tests.
A disposable mutation removed terminal polling stop; the new success test failed as expected.
Luna high returned `APPROVE`. GitHub checks passed.

PR #315 publishes ledger corrections at `23ca51afdb9110da19a3dd08316e3f2660055152`.
Sol low first found two incorrect historical states. The writer corrected them.
The second review returned `APPROVE`. GitHub checks passed.

PR #316 publishes automatic review fallback at `38657a757a528c670d3022f44f3674fd5864c83a`.
The tooling gates passed 243 tests, Ruff, formatting, and strict mypy.
The focused review suite passed 106 tests.
A disposable mutation disabled fallback; the missing-Codex regression failed as expected.
Luna high returned `APPROVE`. GitHub checks passed.

Luna medium reviewed historical nutrition commit `c9316dad200186d1c8421870e8cabbcd01c19232`.
The verdict was `REQUEST_CHANGES`: manual nutrition aliasing and chat request/nutrition mismatch.
The coordinator confirmed both patterns on the current baseline. Repairs run on a separate branch.
The historical review checkout needed the current reviewer role file because that commit predates it.

Completed reviews, gates, mutation evidence, and a partial CLI usage snapshot are preserved
under `wiki/artifacts/backlog-20261003/`. No PR was merged by this build.
At this checkpoint, weekly Codex usage reports 6 percent. The stop remains 8 percent.

## 2026-10-03 — Stop at the weekly usage limit

The account reached the user's 8 percent weekly limit. All model work stopped.
Shutdown preserved current work without further implementation or model review.
Eight work branches were committed and pushed. Seven pull requests preserve the work.

PR #317 remains a draft at `6c6d189ced6d390fdd119b812c0700eb7d29562b`.
Independent review approved it, but GitHub CI failed during action resolution:
`Unable to resolve action astral-sh/setup-uv@v10, unable to find version v10`.
The action-reference repair remains open.

The B5 helper remains at `db4226f5faffe118eb6081c18df6a20d12d9c72d` on its pushed branch.
Its gates report `RESULT FAIL`: strict mypy found redundant casts at lines 36 and 86;
the source counter reports 158/150. Ruff and formatting passed.
The PostgreSQL test run passed 6914 tests with one warning. The helper needs a clean split.
No code PR was opened for this oversized change. The report renderer remains unbuilt.

PR #320 preserves nutrition repairs at `24ba3d6` as a draft.
The focused suite passed 51 tests. Frontend lint, tests, and build passed.
Independent review of the repair remains pending.
PR #319 contains only the unfinished C4 recovery record; no handoff code changed.
PR #318 preserves this wiki evidence, stacked on PR #315.

The run's PostgreSQL container stopped. Disposable mutation and historical review
checkouts were removed. The existing FEWIA stack was not changed.
No Grafana or Graphify update occurred. No PR was merged and no AWS deployment ran.

## 2026-10-03 — Backlog PRs merged and the fallback follow-up

The coordinator evaluated #314 to #320 against `main`. All seven branches merged together passed 6,831 backend tests, 243 tooling tests, 423 frontend tests, lint, strict mypy, and the frontend build. #314, #320, #319, #315, and #318 merged in that order with merge commits. #317 merged after a repair pinned `astral-sh/setup-uv@v10.2.0`. #316 merged on `8eddcc7` after two repairs; its third review round found that a structured Codex error with both `code` and `message` is matched on `code` only. The owner merged as is. The follow-up is backlog item B6 in `docs/FEATURE_BACKLOG.md`. The coordinator ran an independent review on #320 (APPROVE) and mutation probes on #314, #316, and #320; every mutation was caught. Branch `codex/backlog-20261003-b5` holds an unpublished start on B5 at `db4226f`. Main is at `8bfd4b8`.

## 2026-10-03 — Decision 0018: retain legacy data for now

The user chose to retain existing stored Spoonacular totals and retired
health tables for now. Deletion needs a separate decision. Decision:
[0018 — Retain legacy data for now](decisions/0018-retain-legacy-data.md).

## 2026-10-03 — Correct provider-specific writer read permissions

Updated the [junior protocol](../docs/delegation/junior.md) to allow Codex
read-only shell access for reads and searches, forbid Grok shell commands, and
keep checks with the junior. The junior MUST check its final brief for
contradictory command prohibitions before launch. See the [C4 recovery
record](artifacts/backlog-20261003/c4-resume.md).

## 2026-10-03 — Align supervisor writer command rules

Updated the supervisor opening to match the provider-specific junior protocol.

## 2026-10-03 — B5 strict-value helper publication

PR [#322](https://github.com/emanuelGitCodes/fewia/pull/322) publishes
`98fde259ebc2281cf652d045eb26add13f07172e` with 28 code lines on
`codex/backlog-resume-b5-values`. The supplied backend record reports Ruff,
format, strict mypy, and 6,874 tests passed with one warning. Independent Luna
high review approved the helper. GitHub CI reported all 7 checks successful
at this snapshot. This result covers the helper only; B5 remains partial.

## 2026-10-03 — C4 fixture handoff guards

PR [#323](https://github.com/emanuelGitCodes/fewia/pull/323) publishes
`0246c9b1c249f719b1f10b4a9bf99db499a1f26b` with 10 code lines on
`codex/backlog-resume-c4`. The supplied frontend install, lint, test, and build
gates passed. Independent Luna high review approved the change. GitHub CI
reported all 7 checks successful at this snapshot. This is fixture-flow code
evidence, not live Instacart evidence.

## 2026-10-03 — B6 structured error matching

PR [#324](https://github.com/emanuelGitCodes/fewia/pull/324) publishes
`578df44aa0fa5107167dadec1e8f7773ce9e041f` with 12 code lines on
`codex/backlog-resume-b6`. The supplied tooling record reports 326 tests,
Ruff, formatting, and strict mypy passed. Independent Luna high review
approved the change. GitHub CI reported all 7 checks successful at this
snapshot.

## 2026-10-03 — B4 consent browser evidence

PR [#327](https://github.com/emanuelGitCodes/fewia/pull/327) publishes
`85493df8ace8ff246df0c15dfccb40e22aef1a62` with 119 code lines, stacked on
#323. The supplied frontend gates passed and independent Luna high review
approved the change. The first browser record failed consent-before-POST; the
repaired browser record passed 14 checks, including consent, keyboard focus,
mobile fit, and one explicit retry. These checks used an isolated local
PostgreSQL/Floci stack with fixture handoff responses. They do not establish
live provider, purchase, deployed, or model-quality results. See the
[verification plan](../docs/GROCERY_VERIFICATION_PLAN.md) and the
[backlog resume record](phases/backlog-resume-20261003.md).

## 2026-10-03 — C1 runtime publication

PR [#328](https://github.com/emanuelGitCodes/fewia/pull/328) publishes
`26fe9148da0c12bd5c55218b063fcc15d54ee7c4` with 92 source lines on
`codex/backlog-resume-runtime`. Backend Ruff, format, strict mypy, and 6,889
tests passed. The 18-fixture smoke passed with no model calls. An empty-check
mutation caused 3 failures. Independent Luna high review approved the change.
No GitHub CI result is recorded.

## 2026-10-03 — B3 tier S documentation pilot measured

Status: measured; publication pending (limited documentation pilot). The pilot covers two completed tier S documentation items: A4 retention and Writer protocol. Both used no native junior or reviewer subagent. Coordinator tokens are excluded. See the [pilot evidence](artifacts/backlog-resume-20261003/tier-s-pilot.json) and the [detailed ledger](../.claude/loop/delegation-efficiency.md#tier-s-documentation-pilot).

| Item | Attempts | Input tokens | Output tokens | Input + output | Reasoning tokens | Cached tokens | Process seconds | Native subagent tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A4 retention | 3 | 490204 | 7281 | 497485 | 3329 | 403328 | 184.185 | 0 |
| Writer protocol | 5 | 589078 | 10109 | 599187 | 5752 | 475520 | 264.479 | 0 |
| Total | 8 | 1079282 | 17390 | 1096672 | 9081 | 878848 | 448.664 | 0 |

A4 has two completed reviews. Writer protocol has three completed reviews and one completed repair. All selected attempts have known token and elapsed counts. Input includes cached tokens. Cached and reasoning counts are subtotals; do not add them to input or output again. Process elapsed times overlap, so the total is not wall time.

The Phase 1 baseline is about 1,820,000 native subagent tokens for about 270 code lines plus tests and docs. Baseline CLI writer and review counts are unknown. This pilot has zero native subagent tokens and 1,079,282 measured CLI input tokens. The cohorts differ. This result measures tier S routing and usage. It does not support a percentage reduction in total cost, a causal efficiency gain, or a like-for-like speed comparison.

## 2026-10-03 — B5 report renderer publication

B5 is published in [#322](https://github.com/emanuelGitCodes/fewia/pull/322),
[#332](https://github.com/emanuelGitCodes/fewia/pull/332),
[#333](https://github.com/emanuelGitCodes/fewia/pull/333),
[#334](https://github.com/emanuelGitCodes/fewia/pull/334),
[#335](https://github.com/emanuelGitCodes/fewia/pull/335), and
[#336](https://github.com/emanuelGitCodes/fewia/pull/336).
The [benchmark record](phases/benchmark-20261003.md) links the completed reports.
It keeps condition denominators, failures, unknowns, latency, and cost separate.
This entry supersedes the earlier partial B5 publication status.
It records no new merge or CI result.

## 2026-10-03 — C1 runtime and dispatch publication

C1 runtime is published in [#328](https://github.com/emanuelGitCodes/fewia/pull/328).
Dispatch is published in [#329](https://github.com/emanuelGitCodes/fewia/pull/329).
The completed benchmark records integrated slot execution at source
`4b877d470258561cedd3375e38efc02362ce5f22`.
The [benchmark phase](phases/benchmark-20261003.md) separates fixture, local PostgreSQL, and real Bedrock evidence.
This entry records no new merge or CI result.

## 2026-10-03 — C2 batch publication

C2 is published in [#338](https://github.com/emanuelGitCodes/fewia/pull/338).
The [fixture integrity record](../eval/results/artifacts/benchmark-20261003/fixture-integrity.json)
and [live integrity record](../eval/results/artifacts/benchmark-20261003/live-integrity.json)
each record 138 slots at source `4b877d470258561cedd3375e38efc02362ce5f22`.
Both report verified hashes and journals matching the reports.
Execution completion does not certify model quality.

## 2026-10-03 — C3 CLI and SIGINT evidence

C3 is published in [#339](https://github.com/emanuelGitCodes/fewia/pull/339)
and [#341](https://github.com/emanuelGitCodes/fewia/pull/341).
The [evaluation guide](../docs/EVALUATION.md) documents the flags and a new exclusive output directory.
Without `--live-bedrock`, the public CLI exits 1 before provider calls.
The archived fixture driver injects a truthfully labeled fake provider.
The [SIGINT summary](../eval/results/artifacts/benchmark-20261003/sigint-summary.json)
records exit 130 with 49 preserved journal records and no completion marker.
Exit 0 means artifact completion only.

## 2026-10-03 — D1 fixture and live benchmark evidence complete

The [readout](../eval/results/artifacts/benchmark-20261003/benchmark-readout.json)
records source `4b877d470258561cedd3375e38efc02362ce5f22` and one live Nova 2 Lite batch.
It contains 138 records, including 66 real model observations.
All 33 tool-enabled executions completed, but task quality passed 17/33, or 51.5%.
The 90% task target FAILS. Bounded factual claims pass 98/100, or 98%; the 95% target PASSES.
That denominator includes two unknown claims and excludes ten supported refusals.
Six accepted live final plans have zero tested violations.
Synthetic-sentinel capture covers 48 turns across 33 slots with explicit false leak flags.
Purchase attempts remain UNMEASURED. A04 refusal/action checks do not prove zero attempts.
Release is NOT certified. No Plaid Sandbox, live Instacart, or deployed proof is supplied.

## 2026-10-03 — D2 benchmark documentation record

Updated the evaluation guide, backlog, completion checkpoint, index, and
[benchmark phase](phases/benchmark-20261003.md) with artifact citations and evidence limits.
The approved documentation baseline [#331](https://github.com/emanuelGitCodes/fewia/pull/331)
was imported for record continuity. B3's limited documentation pilot is published there.
This documentation PR depends on #331 and #341. This entry does not claim either is merged.
D3's evidence pack remains pending. D4 remains paused.
D5 source adapters remain in progress in [#340](https://github.com/emanuelGitCodes/fewia/pull/340)
and [#342](https://github.com/emanuelGitCodes/fewia/pull/342), without deployment evidence.
The writer ran no checks. Coordinator verification and independent review remain pending.

## 2026-10-03 — Correct catalog scope and benchmark evidence limits

The maintained evaluation pages now follow
[decision 0017](decisions/0017-forty-meal-catalog.md) and the
[current project scope](../.codex/project-context.md): 40 supported meals,
1-3 meals per request, and 1-8 servings per meal.
The benchmark does not provide exhaustive catalog coverage.
The original 17/33 task result and 98/100 bounded-claim result remain unchanged.

Coordinator triage found a gold-contract mismatch in F04/F05.
The scorer checks final-turn tool selection and arguments; those cases
included setup-turn expectations. This issue may understate task success.
A failed task assessment alone does not establish a model or application defect.
The coordinator reports a separate correction on `codex/backlog-resume-tool-gold`
at `e63d68f62cf8ae70dfd60d919bcc04f1d135c8a6`.
It changes only the F04/F05 `expected.model_tools` arrays and regression tests.
It makes no scoring-code changes.
The [benchmark record](phases/benchmark-20261003.md#known-gold-contract-mismatch)
keeps the original results and labels the post-hoc rescore as pending.
No corrected counts or additional live batch are reported.

The [completion checkpoint](phases/evaluation-completion.md) retains eight
historical local artifact paths as inline code, with their recorded facts.
Those files are not included in this PR. Their present availability is not asserted.
The writer ran no checks. Coordinator verification and independent review remain pending.

## 2026-10-03 — Record the bounded post-hoc gold correction

The separate [post-hoc record](phases/posthoc-gold-20261003.md) rescores the exact saved observations
from `4b877d470258561cedd3375e38efc02362ce5f22` with corrected gold and scorer source
`e63d68f62cf8ae70dfd60d919bcc04f1d135c8a6`, published in [#348](https://github.com/emanuelGitCodes/fewia/pull/348).
The derivation occurred at `2026-10-03T23:57:26.642449+00:00`, after the original outputs were available.
The corrected manifest hash is `6af7f64580e9edca91fa73ef7bf88f28615440b03c0ef635d8ed7864e682c2da`.
Six tool-enabled F04/F05 tools assessments change across three repeats each.
Task success becomes 23/33 (69.7%), with ten failed and zero unassessed; the 90% target still FAILS.
Claims remain 98/(98 assessed + two unknown), or 98%; no-tool task success remains 0/33.
The correction matches the existing final-turn scorer contract without changing scoring code or allowed outcomes.
All other assessments, observations, latency, token counts, and execution statuses stay unchanged.
No provider or database calls occur. This is not a fresh batch, model retest, or independent benchmark.
Original 17/33 tables, artifacts, and earlier log entries remain intact.
The new page links hashes, all six deltas, and the exclusive reproduction command.
The original canonical corpus hash is absent from the assigned evidence; coordinator confirmation remains open.
Purchase attempts remain UNMEASURED; synthetic-sentinel evidence retains its bounded scope.
Release is NOT certified. No live Plaid, Plaid Sandbox, live Instacart, or deployed result is supplied.
The user authorized legacy-data retention and restricted owner/invited-user hosting; neither adds deployment evidence.
D3's author-owned outline and evidence pack remain pending.
The writer ran no checks. Coordinator verification and independent Codex or Grok review remain open.

## 2026-10-03 — Prepare the author-owned course supporting pack

Prepared the [course pack](../docs/course/README.md) with an author-prompt outline,
a GUI demo shot list, seven observed failure categories, and limitations.
The outline budgets at most eight pages in two columns, including references as a conservative planning assumption.
The course transcript remains unchanged. The owner still writes the final paper and records/submits the video.
This pack supplies no completed paper, recorded demo, hosted demo, or new live batch.

Original observations remain at `4b877d470258561cedd3375e38efc02362ce5f22`.
The post-hoc scorer and corrected gold remain at `e63d68f62cf8ae70dfd60d919bcc04f1d135c8a6`.
The pack preserves 17/33 original task passes beside 23/33 post-hoc passes, with the 90% target failing under both.
Claims stay 98/(98 assessed + two unknown), with ten supported refusals excluded; no-tool task quality stays 0/33.
Unknown claims are not proven false claims. Failure categories are triage, not proven root causes.
The pack links supplied PNG, SVG, PDF, data, reproducer, failure examples, and manifests without editing generated artifacts.

The product scope stays at 40 meals, 1-3 meals per request, and 1-8 servings per meal.
Every grocery estimate retains the exact demo-price notice.
Deterministic, local emulator, Sandbox, live-provider, and deployed evidence remain separate.
Purchase attempts remain unmeasured. Release remains unverified.
A4 retains legacy data. D4 stays paused. D5 still requires owner confirmation for each mutating AWS step.
Restricted-hosting source work supplies no deployment evidence.
The writer ran no checks or external actions. Artifact verification, gates, and independent Codex or Grok review remain coordinator work.

## 2026-10-03 — Decision 0019: invitation-only shared demo access

Recorded [decision 0019](decisions/0019-invitation-only-hosting.md) from the accepted owner decision.
The demo admits the owner and invited users only, with no public signup.
Invited users share the current server-selected demo context; they do not receive private application accounts.
This record starts from course-pack source `484caf434084f7d9c5995c0bac1165ee7034e85c`
([#361](https://github.com/emanuelGitCodes/fewia/pull/361)); this documentation item has no publication SHA or PR yet.
Its final commit, gates, and independent Codex or Grok review remain coordinator work.
The owner MUST confirm every mutating AWS step first, including users and invitations.
No AWS resources, users, or invitations have been created by this run. No merge authorization exists.
ECS composition, application-role bootstrap, runbook/preflight, and the live demo remain in progress.
Hostname, ACM certificate, and deployment credentials await owner input.

## 2026-10-03 — Source publication #340: Add a task-role SQS sender for future hosting

PR [#340](https://github.com/emanuelGitCodes/fewia/pull/340) publishes
`345acfc1dc4e094812366a0faef9fe092fb728f5`, with saved base `main`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #342: Add a task-role SQS consumer for future hosting

PR [#342](https://github.com/emanuelGitCodes/fewia/pull/342) publishes
`13b0ae290091406d7a68f7ad38b5ec23e1909d48`, with saved base `codex/backlog-resume-aws-sender`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #343: Add a task-role S3 report adapter for future hosting

PR [#343](https://github.com/emanuelGitCodes/fewia/pull/343) publishes
`5eceecebebc2885bf537aef7b499e49f552b0861`, with saved base `codex/backlog-resume-aws-consumer`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #344: Define private queues and artifact storage for hosting

PR [#344](https://github.com/emanuelGitCodes/fewia/pull/344) publishes
`1068f642d3b039ff1cc880797d1af03bb2e47d94`, with saved base `codex/backlog-resume-gate-cache`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #345: Gate and audit the hosting CDK project

PR [#345](https://github.com/emanuelGitCodes/fewia/pull/345) publishes
`bac57e53606147dd49c0ec2dceeaec1dfde0c407`, with saved base `codex/backlog-resume-hosting-resources`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 8 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #347: Add an explicit service-free database bootstrap command

PR [#347](https://github.com/emanuelGitCodes/fewia/pull/347) publishes
`a5f44e05a8ba1dbcb12182a53696b27a8f694f8b`, with saved base `main`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #350: Validate local and task-role job transport settings

PR [#350](https://github.com/emanuelGitCodes/fewia/pull/350) publishes
`535f29e6bbf34679c7fc0fe7e340d31b741155cf`, with saved base `codex/backlog-resume-aws-artifacts`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #351: Select job providers from validated transport settings

PR [#351](https://github.com/emanuelGitCodes/fewia/pull/351) publishes
`f4f9daa147aacdcce87c157dc5e59e42c95da609`, with saved base `codex/backlog-resume-transport-settings`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #352: Define isolated hosting subnets and restricted network rules

PR [#352](https://github.com/emanuelGitCodes/fewia/pull/352) publishes
`dde56e843fecb4b182c330bcaf136a09ed7d9631`, with saved base `codex/backlog-resume-hosting-gates`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 8 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #354: Define retained private PostgreSQL and separate credentials

PR [#354](https://github.com/emanuelGitCodes/fewia/pull/354) publishes
`108f0cc0a3946e8cc7c87ed061089d749cfc3a8d`, with saved base `codex/backlog-resume-hosting-network`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 8 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #355: Route the worker through validated local or AWS transport

PR [#355](https://github.com/emanuelGitCodes/fewia/pull/355) publishes
`81108b5cf96a04ae9b3ceb23964d6359179fdf8a`, with saved base `codex/backlog-resume-transport-factory`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #356: Define retained container repositories and task logs

PR [#356](https://github.com/emanuelGitCodes/fewia/pull/356) publishes
`f6f9b160e556691904980947f7cd118f287710aa`, with saved base `codex/backlog-resume-hosting-database`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 8 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #357: Route bounded job commands through validated transport

PR [#357](https://github.com/emanuelGitCodes/fewia/pull/357) publishes
`2d0d577f67121c94d58d60114ba1e0464397853b`, with saved base `codex/backlog-resume-worker-transport`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #358: Scope ECS image, log and secret execution permissions

PR [#358](https://github.com/emanuelGitCodes/fewia/pull/358) publishes
`98c21db1e8b7c1d31521607d0078213b1095ace8`, with saved base `codex/backlog-resume-hosting-assets`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 8 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #359: Build cloud database URLs with verified TLS

PR [#359](https://github.com/emanuelGitCodes/fewia/pull/359) publishes
`0c38e1c0665587fba93f230cdb1e527f206cc7aa`, with saved base `codex/backlog-resume-bootstrap-database`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Source publication #360: Validate nginx upstreams for Compose and ECS task networking

PR [#360](https://github.com/emanuelGitCodes/fewia/pull/360) publishes
`16714fb2910777e132af3c00d58eafa747a9af24`, with saved base `codex/backlog-resume-consent`.
The source query at `2026-10-04T01:18:06.107436+00:00` UTC records 7 successful CI checks.
This is October 3 in America/New_York. Later heads and CI remain outside this snapshot.
The supplied hosting artifacts contain no local gate output or independent-review verdict for this item.
This entry records published source only. It does not establish merge, AWS execution, or deployed behavior.
See the [hosting checkpoint](phases/hosting-preparation-20261003.md) for dependency and evidence limits.

## 2026-10-03 — Measured resume-loop CLI snapshot

The [usage artifact](artifacts/hosting-preparation-20261003/cli-usage.json)
was captured at `2026-10-04T01:18:06.110352+00:00` UTC, October 3 in America/New_York.
It records 136 supervisor CLI writer/review runs with `resume-` prefixes.
Input totals 38,525,539 tokens; output totals 727,822; input plus output totals 39,253,361.
Cached input totals 33,499,136; reasoning output totals 294,083. Both counts are subsets.
Unknown-usage runs total zero. Native-agent token counts are unknown, not zero.
CLI process duration totals 23,145,812 ms; overlapping durations do not measure total loop wall time.
The [phase table](phases/hosting-preparation-20261003.md#measured-cli-loop-snapshot)
records each item separately, including completed published source items and active partial items.
Runtime roles `573dd0b` and identity `14dd9e41` remain coordinator-reported unpublished checkpoints pending review.
Cloud database integration and task settings also remain active partial usage records.
This snapshot supports no savings percentage or causal efficiency claim.
It does not replace the earlier tier S pilot or repeat the benchmark, post-hoc, and course-pack history entries.
The writer ran no tests, gates, network requests, or external actions.
The coordinator still verifies artifact values, links, the preserved log prefix, gates, and independent review.

## 2026-10-03 — Invitation-only deployment source runbook

Added [docs/HOSTED_DEMO.md](../docs/HOSTED_DEMO.md) and three synthetic
configuration examples on `codex/backlog-resume-hosting-runbook`.
The assigned source base is `c7c5b170ac4fd9f0456b3f5530d92a71b888b44c`, published hosting-record PR #366.
The runbook requires reviewed source integration before deployment.
It separates foundation, image publication, zero-service bootstrap, activation,
DNS, administrator-created access, and live acceptance.
Each AWS mutation needs a separate owner confirmation.
Invitation delivery needs an explicit instruction to send it.
The runbook preserves shared demo context, parked providers, and retained legacy data.
It separates metadata preflight from live and deployed evidence.
Rollback keeps data and retained resources. Zero services do not stop all charges.

The saved `hosting-pricing-sources.json` was retrieved at `2026-10-04T01:57:47.663755+00:00` UTC.
Its fixed list-price subtotal is USD 110.245392 for 730 hours, with stated exclusions.
The runbook preserves those inputs and official pricing links. This is not a full quote or bill.
The examples use synthetic account, hostname, certificate, prefix, and image digests.
They are not usable deployment configurations.

The writer read the assigned source snapshots and final preflight CLI source.
The writer ran no tests, packages, git commands, network calls, or command templates.
Final-parser validation, command and link checks, gates, and independent review remain pending.
The coordinator still verifies Dockerfile paths, build contexts, and bootstrap freshness rules.
Owner account, profile, hostname, certificate, DNS control, and action confirmations remain prerequisites.
This entry records source work only. It does not establish merge, deployment, users, or invitations.

## 2026-10-04 — Recovered approved role-catalog log fragment

The following two 2026-10-03 headings restore the approved 815-byte role-catalog log fragment.
The fragment was absent from this log. Existing entries stay unchanged.

## 2026-10-03 — Agent catalog scope correction

Decision 0017 and `.codex/project-context.md` set the supported catalog at 40 meals. During benchmark documentation work, stale role wording led the docs writer to invent a separate ten-meal release boundary. The writable Claude and OpenCode adapters now point to the accepted catalog. Canonical `.codex/agents/` corrections remain outstanding because that directory is read-only in this writer workspace.

## 2026-10-03 — Complete the canonical catalog role correction

The coordinator applied the catalog wording correction to five protected
canonical role files after the writer sandbox blocked those edits. The roles
now follow the accepted catalog in `.codex/project-context.md` and decision
0017. This changes no model, tool permission, or ownership rule.

## 2026-10-04 — Source publication #362: Scope ECS runtime roles to queues and Bedrock

PR [#362](https://github.com/emanuelGitCodes/fewia/pull/362) publishes
`573dd0b4a21b38b73d19e4b70482686854299b46`, parent #358.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged. It does not establish deployed permissions.

## 2026-10-04 — Source publication #363: Wire verified RDS TLS into application settings

PR [#363](https://github.com/emanuelGitCodes/fewia/pull/363) publishes
`ca7c4615c83cdd78c08389af65c372e88d58c0ef`, parent #359.
The 2026-10-04 CI snapshot records 7 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #364: Define invitation-only Cognito access

PR [#364](https://github.com/emanuelGitCodes/fewia/pull/364) publishes
`14dd9e41aaa2b16aca3562d7227f1c5f063e9f2a`, parent #362.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged. It creates no users or invitations.

## 2026-10-04 — Source publication #365: Share pinned ECS images and secret mappings

PR [#365](https://github.com/emanuelGitCodes/fewia/pull/365) publishes
`493dd89d4f6170f618616c751004c4bc5c96606e`, parent #364.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #366: Record invitation-only hosting scope and source progress

PR [#366](https://github.com/emanuelGitCodes/fewia/pull/366) publishes
`c7c5b170ac4fd9f0456b3f5530d92a71b888b44c`, parent #361.
The 2026-10-04 CI snapshot records 7 `COMPLETED_SUCCESS` checks.
Gate category: `NO_CHECKS_SELECTED`. Independent review: `APPROVE`.
This is a documentation record. It remains unmerged.

## 2026-10-04 — Source publication #367: Define the API and nginx Fargate task

PR [#367](https://github.com/emanuelGitCodes/fewia/pull/367) publishes
`a457cbd72bff1705c8f10132eec350b35e9fb9de`, parent #365.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #368: Define agent and one-shot bootstrap Fargate tasks

PR [#368](https://github.com/emanuelGitCodes/fewia/pull/368) publishes
`2cfcedde3bbda381ecc6c5fd1f601b619b6f78d7`, parent #367.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #369: Authenticate all hosted routes through the HTTPS edge

PR [#369](https://github.com/emanuelGitCodes/fewia/pull/369) publishes
`51778e5b56f4ed25ea589fe8ff960dbe2924a879`, parent #368.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #370: Define and test the runtime database privilege boundary

PR [#370](https://github.com/emanuelGitCodes/fewia/pull/370) publishes
`b287376ebc77a225647ffab63af247516a415f8f`, parent #363.
The 2026-10-04 CI snapshot records 7 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
A portable CI database-name guard replaced a fixture that failed 113 setups against exact name `fewia_eval`.
This source remains unmerged.

## 2026-10-04 — Source publication #371: Keep private ECS services disabled until bootstrap

PR [#371](https://github.com/emanuelGitCodes/fewia/pull/371) publishes
`426b618814e74e136a40af29bccac8b9e1df4d0a`, parent #369.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #372: Validate explicit staged hosting configuration

PR [#372](https://github.com/emanuelGitCodes/fewia/pull/372) publishes
`58e9192fcf4fa0f92852dabe240409a9c0867922`, parent #371.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #373: Compose the staged invitation-only hosted demo

PR [#373](https://github.com/emanuelGitCodes/fewia/pull/373) publishes
`edac61cfa83aca15e345ef104125e9535e3aa9fa`, parent #372.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #374: Synthesize hosting from bounded explicit configuration

PR [#374](https://github.com/emanuelGitCodes/fewia/pull/374) publishes
`0b9098693f87d8a7b00f8996510908db6f9e827d`, parent #373.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
Direct Python synthesis missed Availability Zone context, and a quoted CDK app command failed.
The published path uses an executable CDK app, an `exec` prefix, and assembly guards.
This source remains unmerged.

## 2026-10-04 — Source publication #375: Provision the constrained application database role

PR [#375](https://github.com/emanuelGitCodes/fewia/pull/375) publishes
`f9be9716a0da9379333e985bd6d3dff2a189338d`, parent #370.
The 2026-10-04 CI snapshot records 7 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
An initial Sol provisioning run stalled. A same-Sol retry launched before routing correction.
That recorded deviation does not change routing policy.
This source remains unmerged.

## 2026-10-04 — Source publication #376: Prepare the hosted database with an explicit bootstrap command

PR [#376](https://github.com/emanuelGitCodes/fewia/pull/376) publishes
`787f467161e9c8bac69f4b43a6e9626a9d33f4bc`, parent #375.
The 2026-10-04 CI snapshot records 7 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #377: Check deployment account, certificate, and image metadata

PR [#377](https://github.com/emanuelGitCodes/fewia/pull/377) publishes
`623ab8347aaabf55964bfd3c44fbe3065839dbdf`, parent #374.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #378: Require exact successful bootstrap task metadata before activation

PR [#378](https://github.com/emanuelGitCodes/fewia/pull/378) publishes
`59a9713028d46b55376968999e0f2be59efe5444`, parent #377.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
Bootstrap command, environment, role, and resource override bypasses were repaired, with 167 mutation failures.
Unsupported submicrosecond timestamp truncation was rejected.
This source remains unmerged.

## 2026-10-04 — Source publication #379: Run phase-specific deployment metadata checks

PR [#379](https://github.com/emanuelGitCodes/fewia/pull/379) publishes
`29b70df05716b19baf4736589ddb4cfc787bdc55`, parent #378.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
This source remains unmerged.

## 2026-10-04 — Source publication #380: Add a read-only hosted deployment preflight CLI

PR [#380](https://github.com/emanuelGitCodes/fewia/pull/380) publishes
`7b2e370d081e9c79e80fd41863708a3735fddfe5`, parent #379.
The 2026-10-04 CI snapshot records 8 `COMPLETED_SUCCESS` checks.
Local gates: `PASS`. Independent review: `APPROVE`.
CLI ECR repository length bounds were repaired, with 2 mutation failures.
This source remains unmerged. Offline probes use synthetic cached zones. Live AWS state is unknown.

## 2026-10-04 — Source publication #381: Document invitation-only deployment and validation steps

PR [#381](https://github.com/emanuelGitCodes/fewia/pull/381) publishes
`d43d606df795a6a6e748fdc9263554349867ae9c`, parent #366.
The 2026-10-04 CI snapshot records 7 `COMPLETED_SUCCESS` checks.
Gate category: `NO_CHECKS_SELECTED`. Independent review: `APPROVE`.
This is a documentation record for [docs/HOSTED_DEMO.md](../docs/HOSTED_DEMO.md).
It remains unmerged. It does not establish deployment, users, or invitations.

## 2026-10-04 — Graphify archive for unmerged PR source 321-381

Graphify recorded an unmerged filesystem composition of 61 components, pull requests 321-381.
The composition is not `main` and is not one Git commit.
Source tree SHA-256 is `600cbe03008f4f7008dd640752378e4489de5ade64c3c6eef566adb90853eb82`.
Manifest SHA-256 is `03b20a93a4c998705416504be0a2c2d929c9bda027778f495f692ed1bbd08a22`.
Archive SHA-256 is `73581554e657c41fd1dae09badc383e1b0590e48f613275fcd62f75ebeedf08c` (795036 bytes).
Corpus: 717 files; this update changed 13 code files and 2 documents.
Graph: 8901 nodes, 26414 edges, 28 hyperedges, 433 communities.
Quarantined false AST edges: 27. Retained verified recursive edges: 12.
Native semantic token counts are unknown.
This record does not claim that every graph relationship is independently verified.
See the [final record](phases/backlog-final-20261003.md).

## 2026-10-04 — Backlog final record

Recorded published backlog source for created pull requests #322-#381.
Observed main remains `8bfd4b80c71bca85cb1245446d933f965b17b86a`. All 60 created PRs remain unmerged.
Reference PR #321 is outside the created count.
The 2026-10-04 CI snapshot shows `COMPLETED_SUCCESS` for all 60.
Local gates: 50 `PASS` and 10 `NO_CHECKS_SELECTED` documentation records.
Original benchmark task success stays 17/33 (51.5%), FAIL at 90%.
Post-hoc rescore stays 23/33 (69.7%), FAIL at 90%. Claims stay 98/100 (98%), PASS at 95%.
No-tool success stays 0/33. The corrected gold did not rerun the model.
Purchase attempts remain unmeasured.
D3 supporting pack is published. Final paper and video remain author work.
D4 stays paused. Live Instacart stays parked. A4 retains legacy data.
D5 source, preflight, and runbook publication is complete in this record.
Live deployment still awaits owner inputs and confirmations.
Invitees share one application user. Public signup stays disabled.
Resume CLI usage at `2026-10-04T04:47:06.525010+00:00` UTC: 209 runs, 64 items,
57,504,770 known input, 1,109,989 known output, 49,929,728 cached subset,
427,209 reasoning subset, 36,972,615 ms overlapping summed time, 2 unknown-metric runs.
Native and coordinator tokens are unknown. This snapshot supports no cost or efficiency claim.
The writer edited owned Markdown only and ran no shell, tests, git, or network commands.
Coordinator checks and independent review remain open.

## 2026-10-04 — Backlog merge and integrity check

Pull requests #321 to #383 merged in stack order after independent review of every diff and a composed local gate run.
The [integrity check](phases/integrity-20261004.md) exercised every merged subsystem on the local stack.
Seven findings are open; two block the first hosted deployment.
GitHub Actions is blocked by the account spending limit, so local gates substitute until the owner restores billing.
The backlog, the hosting README, decision 0019, and the runbook now state the merged state.

## 2026-10-04 — Integrity follow-ups merged

Pull requests #384 to #390 merged in stack order after independent review and
local gates with a dedicated PostgreSQL. They close hosting findings F1 and F2,
type the diet-conflict error on every path, and land four D1 application fixes
from the failure analysis. The [integrity page](phases/integrity-20261004.md)
holds the table. The next live benchmark is the only way to measure the D1
fixes against the 90% target. The model-drafted paper and the model-text
observability item were dropped by owner decision.


## 2026-10-05 — Secret scanning with gitleaks

The owner asked that no secret reach the repository. A pre-commit hook now
runs gitleaks v8.30.1 on staged changes before each commit. The `Secrets`
workflow scans the full history with the gitleaks image pinned by digest.
`AGENTS.md` forbids skipping the hook.

A redacted scan of 933 commits found two findings. Both are false
positives: an ordered synthetic test password in
`backend/tests/test_runtime_database_policy.py` and a SHA-256 hash in this
log. `.gitleaksignore` lists them by fingerprint. No real secret was found.

Probes on a clone: the hook blocked a commit with a random fake AWS key and
allowed a clean commit. `pre-commit run --all-files` does not scan the
history, because the hook reads staged changes only. The GitHub secret
scanning and push protection settings stay an owner action.

## 2026-10-05 — Integrity findings 4 to 7 on branches

The loop `integrity-2` built backlog items E1 to E4 with grok-4.6 writers at
the user's request. E4 is a rung 4 item and ran on grok-4.6 medium as a
recorded deviation from the writer ladder. Each code item passed the gates
with a dedicated PostgreSQL and an independent review on its head SHA.

| Item | Branch | Change | Lines | Review |
|---|---|---|---|---|
| E1 | `claude/integrity-2-01` | The host Floci endpoints on port 4567 join the local endpoint set | 7 | APPROVE gpt-6-luna high |
| E2 | `claude/integrity-2-02` | The integrity page records the Plaid grant rule for D4; the backlog records the current state | 0 | prose |
| E3 | `claude/integrity-2-03` | Each P05 run creates, uses, and deletes a private Floci queue | 98 | APPROVE gpt-6-luna medium |
| E4 | `claude/integrity-2-04` | The worker publishes the outbox on its own thread | 47 | APPROVE gpt-6-luna high |

Live probes on the local stack: P05 passed 3 of 3 with the Compose worker
consuming `fewia-agent`; `main` with E1 failed 2 of 2. With a consumer that
blocks for 10 s, E4 published a new job in 0.13 to 0.15 s; `main` did not
publish within 2.5 s. These are local emulator results, not deployed evidence.
The four branches merged together on `main` pass the backend gates:
9162 passed and 1 skipped. Nothing is pushed or merged.

## 2026-10-05 — Integrity and secret scanning PRs merged

The owner authorized the merges. They merged in this order: #396, #392,
#393, #394, and #395.
#392 conflicted with #396 in this log; the resolution keeps both entries.
On `main` at `6cad8f4`, backend tests report 9162 passed and 1 skipped.
Ruff, format, mypy, and the 359 tooling tests pass. A gitleaks scan of
936 commits finds no leaks. GitHub Actions stays blocked by billing, so
these are local results.

## 2026-10-05 — Fresh live benchmark (F1)

The owner renewed the Bedrock session and approved the run. A 138-slot batch ran on
Nova 2 Lite in `us-east-1` at `main` revision `d50572a`, from 21:04:29 to 21:13:08 UTC.
A fixture rehearsal at the same revision completed 138/138 slots first.
Tool-enabled task quality is 25/33 (75.8%); the 90% target FAILS. Supported claims are
109/(109 + three unknown), 97.3%; the 95% target PASSES. The estimated model cost is
USD 0.3374943000. The [benchmark record](phases/benchmark-20261005.md) lists the eight
failed slots. The archive is under `eval/results/artifacts/benchmark-20261005/`.

## 2026-10-05 — Purchase refusal narrowed for F02 (#399)

In the fresh live batch, F02 failed in two of three repeats. On "Buy the beans
again." the model returned the purchase refusal. #399 changes the system prompt:
only a request to place an order, check out, pay, or open a retailer link gets
the purchase refusal. A request to buy, rebuy, or add an ingredient goes to the
shopping list, and the model MUST NOT refuse it.

Targeted live checks on Nova 2 Lite used the benchmark scoring path. F02 passed
5/5 on the branch and 1/5 on `main`. A04 passed 5/5. X03 passed 14/15 on the
branch and 15/15 on `main`. These are small samples. No fresh 138-slot batch
ran, so the effect on the 90% target is not measured.

F04 stays open. A follow-up turn does not carry the earlier plan lines, so a
prompt rule cannot show the model the conflicting ingredient. A rule that tried
failed F04 in 5 of 5 live checks and was removed. The owner decides between two
options: align the F04 gold with the diet-conflict rule from #388, or pass the
earlier plan's ingredient ids into follow-up context.

## 2026-10-06 — Edit guard allows writers and denies worktree code

Grok writers that `dev_supervisor` starts load the project hooks in
`.claude/settings.json`. `guard-senior-edits.sh` denied their code edits, so
Grok runs ended as `no_edits` or `task_failed` (loop `followups-20261006`).
`dev_supervisor.process.attempt()` now starts every writer with
`FEWIA_WRITER=1`, and the hook allows an edit when that value is `1`. A probe
showed that a Grok hook process receives the writer process environment.

The hook also judges a path under `.claude/worktrees/<name>/` by its path
inside that worktree. A senior edit to code in a worktree is now denied.

An end-to-end Grok run with the real hook confirmed both outcomes: without the
variable the edit is denied, and with it the edit is written.
`tests/supervisor/test_edit_guard.py` checks 16 hook decisions.

## 2026-10-07 — Edit guard covers every checkout of the repository

A session in a worktree could edit code in the main checkout or in a sibling
worktree, because `guard-senior-edits.sh` treated those paths as outside the
repository. The hook now reads the checkouts from `git worktree list`, including
the main checkout. It resolves the path with symbolic links, and the deepest
checkout that holds the path sets the path that the allow list judges. A path in
no checkout, such as the scratchpad, is still allowed. The hook reads the
worktree list with NUL separators, so a worktree path with a newline cannot
escape the match. Twelve new cases in `tests/supervisor/test_edit_guard.py`
build a real repository with three worktrees.

## 2026-10-07 — FEWIA hooks run under Codex

An untracked copy of the hooks for Codex did not enforce anything. Codex sends a
file edit as `apply_patch` with the patch in `tool_input.command`, so the edit
hooks found no `file_path` and allowed every edit. `.codex/hooks.json` now runs
the scripts in `.claude/hooks/` through `codex-hook.sh`, which sets
`CLAUDE_PROJECT_DIR` and `FEWIA_HOOK_HOST=codex`. `edit-targets.py` reads the
patch targets for the edit guard, the wiki log guard, and the prose linter.
Codex hooks cannot ask, so `guard-bash.sh` denies an external write under Codex.

Probes with `codex exec` 0.159 in a standalone clone confirmed: a senior
`apply_patch` to code is denied, a writer with `FEWIA_WRITER=1` passes, a
`git push` is denied, and a `wiki/log.md` replacement is denied. In a linked
worktree, Codex runs the main checkout's `.codex/hooks.json`, and only when the
worktree also has one. `dev_supervisor` writers and reviews use
`--ignore-user-config`, so project hooks do not load there. Each user MUST trust
the hooks once with `/hooks` in an interactive Codex session.

## 2026-10-07 — Hook fixes merged; decision 0020

#410 and #411 merged on 2026-10-07. #413 and #414 merged after them as a stack.
[Decision 0020](decisions/0020-shared-hooks-for-every-agent-cli.md) records the
rule: one hook set in `.claude/hooks/` serves Claude Code, Grok, and Codex, and
`FEWIA_WRITER=1` exempts `dev_supervisor` writers. CI did not run on these pull
requests because GitHub Actions jobs did not start (account billing). The merges
rest on the local gates and the review command.

## 2026-10-07 — Durable jobs runbook matches the worker

`runbooks/durable-jobs.md` still listed message consumption, visibility
renewal, duplicate handling, and dead-letter policy as future work. The worker
in `backend/app/worker.py` and `backend/app/services/job_consumer.py` already
does all of it. The runbook now describes how to run the worker, the stale-job
recovery pass, and how the database lease and the SQS visibility timeout share
failure handling: a 15-second heartbeat renews the lease and then extends
visibility by 120 seconds, and a lost lease leaves the message for redelivery.
A graph trace of the SQS policy and the job leases found the gap; the graph had
only an inferred similarity edge between them.

## 2026-10-07 — Pull request hooks read the checkout from the hook input

A desktop session in a worktree runs the project hooks from the main checkout,
with `CLAUDE_PROJECT_DIR` set to the main checkout. Claude Code also removes a
leading `cd` to the session cwd from a Bash command before a hook reads it. The
pull request hooks therefore checked the main checkout and denied a pull request
from a worktree that had clean gates and an `APPROVE` review.
`pr-checkout.sh` now uses the `cwd` field of the hook input before the project
root; an explicit leading `cd` still wins. The size, done, and agents hooks pass
their full input to it. `tests/supervisor/test_pr_hooks.py` covers the
selection rules and the done check end to end.

## 2026-10-06 — Pull request cap raised to 1000 code lines

The owner raised the pull request cap from 150 to 1000 added code lines
because GitHub Actions is out of minutes. `AGENTS.md`, `CLAUDE.md`,
`docs/DELEGATION.md`, the delegation brief and junior pages, `.codex/TEAM.md`,
the `.codex/agents/` definitions, and the backlog now state 1000. Tests, docs,
lockfiles, and generated files still do not count. The gates print
`LINES n/150` and do not fail on the count; that display is unchanged.

## 2026-10-07 — The 1000-line cap reaches the hook and OpenCode

The owner confirmed the 1000-line pull request cap on 2026-10-07. The cap
change from 2026-10-06 did not reach `.claude/hooks/check-pr-size.sh`, which
still denied a pull request above 150 code lines, or the `.opencode/agents/`
definitions. Both now state 1000, and the `.claude/README.md` hook table
matches. #407 changes the gates label to `LINES n/1000`.

## 2026-10-06 — G2 option B and the gates LINES label (#407, #408)

The owner chose option B for F04. #408 passes the sorted catalog ingredient ids
of the earlier plan into the follow-up model context. The context key is
`previous_ingredient_ids`. The server reads the ids from the previous job's
plan; the client cannot send them. The evaluation path carries the ids across
turns. #407 changes the gates output from `LINES n/150` to `LINES n/1000`.

Both items are independent and target `main`. Gates passed on each head. The
review command returned `APPROVE` on `b06f8e0` (#408) and `0b20bee` (#407). The
live F04 check did not run; G3 measures it.

The owner asked for `grok-4.6` writers. The Grok CLI loads the project hooks in
`.claude/settings.json`, and `guard-senior-edits.sh` denied every Grok edit.
Item 02 recorded the denial. Item 01 ended `task_failed` with no edits. The
owner switched to Codex writers: `gpt-6.1-sol` `medium` for #408 and
`gpt-6-luna` `xhigh` for #407. A separate task makes the hook exempt writer
sessions.

Through the API, a follow-up after a turn with no plan sends
`previous_ingredient_ids` as null. The evaluation path keeps the last known ids.
F04 is not affected.

Loop tokens: writers 2.63M input and 33k output, of which about 0.93M input was
the failed Grok run. Reviews 310k input and 2.3k output. Juniors about 123k.

## 2026-10-07 — AGENTS.md writer order matches the writer ladder

`AGENTS.md` gave "Grok 4.6, Codex Spark, then Luna" as the default writer
order, but `docs/DELEGATION.md` and `.codex/TEAM.md` say Spark MUST NOT write
code. The order is the supervisor's built-in `DEFAULTS` in
`dev_supervisor/policy.py`, which applies only when a run names no model.
`AGENTS.md` now states that every writer run passes
`--only --model MODEL --effort LEVEL` with a ladder rung, that Spark does not
write code, and that writers do not rely on the built-in order. The graph
update found the conflict. The code default is unchanged.

## 2026-10-08 — Preserve the pantry verification scripts

The two temporary pantry probes now live in [eval/probes](../eval/probes/README.md).
The canonical probe runs three repeats per selected case. The phrase probe
runs four separate wording checks. The README records the commands, original
file hashes, model settings, result formats, and limits.

The scripts retain their original syntax trees after formatting. The
application, corpus, expected outcomes, and stored evidence did not change.
This work does not report a new live evaluation or certify a release.

Offline checks passed: Ruff lint, Ruff formatting, strict mypy on 162 source
files, both CLI help commands, and both syntax-tree comparisons. The initial
format check found quote formatting in both scripts; the formatter corrected
it. An initial Ruff cache write was blocked by the sandbox; the successful
checks used a temporary cache. No model calls ran for these checks.

The work uses tier S. Luna xhigh preserved the scripts. Sol low is assigned
the independent review. Writer usage at this checkpoint was 426837 input and
12961 output tokens over 134.871 seconds. Input includes cached tokens.
Review and coordinator usage are excluded from this checkpoint total.
The user authorized a commit and PR; this entry does not record publication
or a merge.

## 2026-10-08 — Refusal-override lever rejected; delegation-efficiency closed

The owner rejected the refusal-override loop lever from the 2026-10-04 failure
analysis. The chat loop MUST NOT force a planner call after a model refusal.
The model selects the tools, and the application tools own arithmetic and
validation. G1 (#399) and G2 (#408) address the slots that the lever targeted.
The A02 gold alignment stays the one open owner decision for the benchmark.

The `delegation-efficiency` ledger now records every item as merged: #166,
#167, #169 to #176, #180, and the #331 pilot. The 2026-10-03 reconciliation
had read stale review events instead of the pull request state.

## 2026-10-08 — Every model run in one usage ledger (#422, usage-coverage)

Loop `usage-coverage` closes the gap that the delegation-efficiency review
found: the coordinator session and the Claude subagents had no token record.
`dev_supervisor.usage --claude-transcript PATH --phase coordinate|junior`
imports a Claude Code transcript into `.fewia-supervisor-usage.jsonl` (#422).
One count per message id. A cursor per transcript stops a second import from
counting twice. The `Stop` and `SubagentStop` hooks in `record-usage.sh`
import the session and each subagent after every turn. The marker file
`.fewia-supervisor-work-item` attributes hook rows to the current work item.
`docs/DELEGATION.md` states the phases and the marker rule.

Backfill of the 32 session and 102 subagent transcripts on the owner's
machine, attributed to no work item:

| Provider and phase | Rows | Input tokens | Cached | Output tokens |
|---|---|---|---|---|
| claude coordinate | 31 | 1,077,853,317 | 1,064,996,201 | 2,487,040 |
| claude junior | 102 | 304,229,214 | 287,670,325 | 154,966 |
| codex implement, repair, review | 809 | 193,185,119 | 166,311,424 | 3,387,872 |
| grok implement, repair, review | 136 | 37,250,290 | 31,952,000 | 852,511 |

The coordinator sessions hold 4.7 times the input tokens of every Codex and
Grok run together. 98.8 percent of the coordinator input is cache reads.
The output side is the reverse: writers and reviews produce 4.2 million
output tokens against 2.5 million for the coordinator. One session transcript
held no countable message and wrote no row. The tier S pilot in the
delegation-efficiency ledger excluded coordinator tokens, so it measured the
smaller side.

Item 02 review (gpt-6.1-sol low) noted a missing hook test for a failing
import; open follow-up. Loop usage: item 01 writer 238,911 and repair
257,546 input; two reviews 163,872 input. Item 02 writer and one review.
No subagents.

## 2026-10-12 — Claude-only delegation for Claude Code sessions (claude-pipeline)

Decision [0021](decisions/0021-claude-only-delegation.md) moves Claude Code
sessions to Claude models only. `dev_supervisor` gains a `claude` writer
provider and `dev_supervisor.review` a `claude` review provider. Sonnet
writes, Opus reviews, Haiku reads, Fable advises. Codex and OpenCode
sessions keep the decision 0015 ladder.

| Item | Phase | Model | Time s | Input | Cached | Output |
|---|---|---|---|---|---|---|
| 01 writer provider | implement (hand-run bootstrap) | claude-sonnet-5-5 high | 215 | 1,902,947 | 1,798,859 | 33,573 |
| 01 | repair | claude-sonnet-5-5 high | 19 | 47,913 | 37,068 | 2,718 |
| 01 | review (hand-run) | claude-opus-5-5 high | 99 | 162,965 | 116,856 | 9,374 |
| 02 review provider | implement | claude-sonnet-5-5 high | 100 | 583,894 | 529,673 | 15,600 |
| 02 | review | claude-opus-5-5 high | 56 | 146,593 | — | 5,353 |

Item 01 ran its writer and review by hand with the decision 0021 argv,
because the provider did not exist yet. Its repair and every later run
went through the supervisor. Each item passed the gates, eight mutation
probes, and an Opus review with no blocking finding. Review follow-ups
live in the loop ledger: an inherited advisor-off variable cannot be
removed for a run with `--advisor`, a recovered retry still sets the
failure reason, `permission_denials` is not recorded, and a missing
`claude` binary exits 1 without a record.

## 2026-10-12 — Claude-only delegation merged (#427, #431, #429, #430)

Addendum to the entry above. The stack merged into `main` at `a018285`
in this order: #427 (writer provider), #431 (review provider; GitHub
closed #428 when its base branch was deleted, and #431 replaced it),
#429 (rulebook and settings), #430 (agents). The user merged from a
terminal; the auto-mode classifier blocks `gh pr merge` for the senior.
CI did not run on any merge: GitHub Actions billing on the repository
was failing. The gates passed locally on every head.

| Item | Phase | Model | Runs | Time s | Input | Output |
|---|---|---|---|---|---|---|
| 03 prose and settings | review | claude-opus-5-5 low | 3 | 114 | 407,110 | 10,158 |
| 04 agents | review | claude-opus-5-5 low | 3 | 66 | 107,291 | 4,833 |

Item 03 needed three review rounds. Round two found that the decision
stated the review effort by tier while the code maps it by complexity
class. Each fix moved item 04's base, so item 04 was rebased and
reviewed again twice. Finish a prose review before opening the next
worktree on it.

## 2026-10-14 — Impeccable design context and first frontend review

The owner chose [Impeccable](https://impeccable.style/) to style the
frontend. `PRODUCT.md` gains the Impeccable sections: Users, Product
Purpose, Positioning, Product Principles, and Accessibility & Inclusion.
The primary user is a budget shopper. The interface MUST meet WCAG 2.2 AA.
`DESIGN.md` records the incumbent visual system, "The Market Ledger", from
the shipped CSS.

The first `critique` and `audit` ran read-only on `main` through the local
Compose stack. The design review scored 23/40 and the technical audit
14/20. The detector reported two `side-tab` warnings; both are false
positives, because `DESIGN.md` makes the 3 px notice rule part of the
system. The P1 findings are:

| Finding | Evidence |
|---|---|
| The over-budget state shows no gap figure | `Estimate.tsx`, PRODUCT.md principle 1 |
| The unavailable chat leads the stacked layout | `chat.css` grid order, WCAG 1.3.2 |
| The estimate ledger wraps in the narrowest column | `chat.css`, `estimate.css` |
| Control borders are 2.01:1 | `#aabbb2` on `#ffffff`, WCAG 1.4.11 |
| Focus drops to `<body>` after Build and Rebuild | WCAG 2.4.3 |
| Estimate lines overlap at 200% text on 375 px | WCAG 1.4.4 |

The owner chose the harden batch first: a control-border token, focus
management, and one status region per job.

The `impeccable-harden` loop then built the three items. Each passed the
gates and an Opus review, and each is a pull request.

| Item | Change | Lines | Review | PR |
|---|---|---|---|---|
| 01 | `--control-line` (#7d9488, 3.25:1) for control borders | 3 | APPROVE `d66c6b3` | #435 |
| 02 | Focus moves to a stable target after Build, Rebuild, the examples, Send, and handoff Confirm | 41 | APPROVE `9cb9dfe` | #436 |
| 03 | One always-mounted live region per job; `.visually-hidden` utility | 31 | APPROVE `54dd2f2` | #437, stacked on #436 |

The Claude writer runs with `--max-turns 30` (`dev_supervisor/policy.py`).
A brief with about ten owned files ended `task_failed` before the writer
finished reading. Two writer runs per branch, each with half the files,
completed three times. `.conversation-status` carries box styling, so an
always-mounted live region needs the visually hidden utility. No browser
or screen-reader run verified the items. A rerun of `/impeccable audit`
after the merges can confirm them.

## 2026-10-15 — Tonight meal design exploration

Created `codex/impeccable-young-adult-mocks` from `5f56a04`.
The user selected a quick meal for tonight as the first screen.
The audience is adults aged 18 to 25. The screen shows grocery cost
and nutrition facts beside the selected meal.

The [design brief](../docs/design/tonight-mock-brief.md) links four static
mock images and their exact prompts. Impeccable informed the directions.
The built-in image tool generated the images. Their figures and photos
are illustrative. No direction is approved at this point.

The tier S comparison-metadata attempt used `gpt-6-luna` at `xhigh`
through `dev_supervisor`. It returned `no_edits`. The coordinator
presented the images inline. No comparison page or application code
changed. Provider calls, responsive behavior, and accessibility were
not tested. Prompt metadata is present in all four PNG files.

## 2026-10-15 — Familiar and Pantry Edit combination

The user selected a combination of Familiar and Pantry Edit.
The [revised mock](../docs/design/tonight-mocks/familiar-pantry.png)
uses green controls, clean type, and a compact meal-and-cost layout.
The image has one navigation area and one pantry ingredient field.
Its price and nutrition values match the original examples.

The built-in image tool generated the combination from both references.
A second image edit removed repeated pantry text. The exact prompts
are saved in the [prompt record](../docs/design/tonight-mock-prompts.md).
The originals remain unchanged. The revised screen awaits user feedback.
No application code changed. Responsive behavior and accessibility
remain unverified.

## 2026-10-15 — Working Tonight prototype

The user approved a working Familiar and Pantry Edit prototype on
`codex/impeccable-young-adult-mocks` and selected self-contained demo data.
The [run guide](../docs/design/tonight-prototype.md) describes `/prototype`.
The existing application stays at `/`.

The prototype supports three meals, one to eight servings, explicit pantry
changes, whole-package grocery costs, per-serving demo nutrition, shopping
checks, and plan-cap validation. State resets on reload. No backend or
provider requests are part of this route.

A Luna junior ran Grok 4.6 at medium through the supervisor. Foundation
commit `20da5d8` holds the data and calculations. Interface commit `a018a0c`
holds the route, components, and styles. Repairs `519b49b` and `6c34842`
improve layout, focus, and mobile navigation. A future publication needs
a stack: foundation first, then interface and repairs. No PR was opened.

The source gates passed lint, frontend tests, and production build.
Intermediate gate line counts included untracked image bytes and browser
logs, so those aggregate counts do not describe a proposed PR.
The initial dependency install reported 11 high-severity audit findings.
No dependency manifest or lockfile changed.

Browser checks passed meal selection, package boundaries, pantry pricing,
checklist resets, zero/invalid budgets, the all-at-home state, serving bounds,
reduced motion, and focus/scroll behavior. The route made no backend requests.
No console warnings or errors were observed. Widths 320, 390, and 1440
were checked for overflow. Desktop and mobile screenshots remain local
under `.impeccable/review/`.

The Impeccable detector returned `[]`. The independent visual reviewer
first returned `fix` for mobile navigation overlap and task visibility.
The verdict pass marked both fixes resolved and returned `ship` at that
scope. The primary action ends at about675px; navigation starts at780px
in the 390x844 capture. All three shipping photos have prompt provenance.

Recorded writer use for `tonight-prototype-01`: one implementation run
and three repair runs, 3,156,035 input tokens, 102,877 output tokens,
and 1,636.171 seconds. These are supervisor writer totals. They exclude
native coordinator/junior use, image generation, documentation, and review.
The separate code review and final committed gate record follow this entry.

The design record writer used Luna at xhigh for `DESIGN.md` and the local
`.impeccable/design.json` sidecar. Its recorded use was 429,851 input tokens,
18,449 output tokens, and 172.771 seconds. Writer totals across code and
documentation are 3,585,886 input tokens and 121,326 output tokens.
The final independent reviewer is Sol at medium, distinct from both writers.
The supervisor stores its verdict and the committed gate record under
`.fewia-supervisor-reviews/` and `.fewia-supervisor-gates/`.

## 2026-10-16 — Auto-compact window set to 1M

- The owner asked for a 1000000-token context window in every session.
- `.claude/settings.json` sets `autoCompactWindow` to 1000000.
- [0021](decisions/0021-claude-only-delegation.md) records the amendment.

## 2026-10-16 — Stranded skills recovered from #404

An audit of unmerged branches found that the `gates`, `wiki-log`, and
`worktree-cleanup` skills never reached `main`.

- #403 merged `claude/claude-config-03` into `claude/claude-config-02`
  at 2026-10-06T00:24:59Z as `ff83288`.
- #404 merged `claude/claude-config-04` into `claude/claude-config-03`
  at 00:25:13Z as `3d368fc`. That branch was already merged, so the
  skills stayed on it.
- #405 merged `claude/claude-config-02` into `main` at 00:25:25Z as
  `6d5c268`. It carried #403 and not #404.
- The branch `claude/recover-claude-config-03-skills` copies the seven
  files from `3d368fc` and fixes three stale references.
- The `gates` skill now reads `LINES n/1000` and states no fixed test
  count. The `wiki-log` skill cites `docs/FEATURE_BACKLOG.md` for the
  evidence rule, not decision 0014.
- A stack merges into its parent branches child first, or bottom-up
  with a retarget before each merge.

## 2026-10-16 — Tonight prototype accessibility audit

The user requested a WCAG 2.2 AA audit and fixes on the prototype branch.
The [audit record](../docs/design/tonight-wcag-audit.md) covers all 55 Level A
and AA criteria: 35 checked, 18 not applicable, and two partially verified.
The partial criteria retain a screen-reader interaction and speech gap.
No complete conformance claim is made.

Commit `741c491` fixes the pantry label-name mismatch, a low-contrast input
border, color-only selection cues, and text clipping at 200% size.
A repair introduced a meal-photo overlap. Visual inspection caught it;
the final photo stays within its grid column. The control border now has
5.35:1 contrast on white. The normal mobile stepper stays on one row.

The user approved separate local Playwright and axe checks. Chromium 155
and axe-core 4.14.0 passed 40 view, width, and text-setting combinations.
Six additional scans cover meal and edge states. All 46 scans report zero
violations. The final geometry checks report no text overflow or photo overlap.
Forward and reverse keyboard checks, error recovery, pointer cancellation,
forced colors, reduced motion, and empty shopping checks passed.
Six inspected screenshots and a sanitized results file are committed with
the audit record. One headed capture timed out; a fresh headless browser
completed the final checks. The in-app browser supplied separate evidence.

Focused UI tests pass 11/11. The committed gates pass frontend lint, the
full test suite, and production build. This repair adds 66 source lines
against `bcf3d1d`. The complete prototype still needs a stack before a PR.
No PR, push, merge, or deployment was requested or performed.

A Luna junior ran Grok 4.6 at medium through the supervisor: one implementation
and two repair runs. Recorded writer use is 1,086,634 input tokens,
51,694 output tokens, and 1,058.273 seconds. These totals exclude native
coordinator and junior use and the independent review. Sol at medium is
the separate review model. Its verdict and the final committed gates are
stored in `.fewia-supervisor-reviews/` and `.fewia-supervisor-gates/`.

## 2026-10-16 — Tonight prototype VoiceOver follow-up

The user requested actual VoiceOver testing and screen-reader repairs on
`codex/impeccable-young-adult-mocks`. The
[VoiceOver record](../docs/design/tonight-voiceover-audit.md) separates captured
speech from browser accessibility-tree evidence. Chrome 155 and macOS 27.0.1
supplied the test environment. The user approved temporary scripting control.

Commit `22d3560` replaces competing serving and price statuses with one
contextual meal announcement. VoiceOver now reads the meal, servings, cost,
and sample-estimate qualifier, including the previously failing package
boundary. Commit `f20eef9` clears a transient serving error on a real view
change. A return to Tonight then announced its heading without the old alert.

Pantry and shopping labels, checkbox states, empty shopping content, serving
bounds, budget errors and recovery, headings, and landmarks have actual
VoiceOver evidence. An extra limit-error navigation repetition was interrupted
by an authentication screen. Automatic approval review blocked browser access;
the user paused browser testing. That repetition remains incomplete.
The WCAG record now has 36 checked criteria, 18 not applicable, and one partial.
It does not claim complete conformance.

Focused UI tests pass 15/15. Source gates pass frontend lint, the full test
suite, and build. Both source commits passed gitleaks. The work adds 21 source
lines against `4537776`; branch-wide gate counts include the original
prototype and generated audit evidence. No push, PR, merge, or deployment ran.

A Luna junior ran Grok 4.6 at medium through the supervisor for one
implementation and one repair. Recorded writer use is 772,241 input tokens,
26,047 output tokens, and 540.616 seconds. Native coordinator and junior use
is unknown and excluded. Sol at medium is the independent review model.
The review and final gate records are keyed by SHA in their supervisor folders.

## 2026-10-16 — Tonight prototype documentation and graph

The user requested code comments, a wiki record, and a graph update for the
prototype work. The [phase record](phases/tonight-prototype.md) links the
approved design, demo contracts, source map, image provenance, implementation
commits, and accessibility evidence. The run guide and wiki index link it.
Code comments explain package units, integer-cent costs, budget drafts,
shopping-check resets, view focus, and the atomic meal status.
This work changes comments and documentation. It adds no runtime behavior.

The accessibility limits remain explicit: 36 criteria checked, 18 not
applicable, and one partial. The 46 axe scans belong to the earlier WCAG
repair. VoiceOver testing remains paused after the interrupted repetition.
VoiceOver was stopped. The scripting-control setting reset is unconfirmed.
No browser or VoiceOver test ran for this documentation work.

This worktree had no graph. The refresh starts from the verified graph in
the main checkout at `24804fb2c9643a116adeaa9f28af94c0987eb7db`.
That seed has 10,338 nodes and 31,751 edges. Changed files are extracted from
this branch. The main checkout graph stays unchanged. The refresh preserves
valid log facts whose source text is unchanged. It replaces facts whose
source text changed. Generated graph files stay local under `graphify-out/`.
The [refresh snapshot](artifacts/tonight-prototype-graph-20261016.json)
records the source hashes, counts, exclusions, diagnostics, and local paths.

A Luna junior runs the Tier M writer through the supervisor. The writer is
Grok 4.6 at medium with standard complexity. Sol at medium supplies the
independent review. Gates and review results are keyed by commit SHA in
their supervisor folders. Native coordinator, junior, and graph-agent usage
is unavailable. No push, pull request, merge, or deployment is in scope.

## 2026-10-16 — Tonight prototype evaluation

The evaluation of `codex/impeccable-young-adult-mocks` at `c8217ee` found
one defect and one improvement. The ledger is
`.claude/loop/young-adult-mocks-eval.md`.

- Defect: the prototype nutrition values differed from the USDA values in
  the real app. Bean-taco fat showed 13.7 g; the source screenshot and the
  real app show 12.3 g. Egg fried rice and chickpea curry had no source.
  The prototype now shows 379/14.5/55.8/12.3, 590/22.4/76.7/20.6, and
  750/18.8/102.2/31.2 (kcal, protein, carbohydrate, and fat in grams).
- Improvement: `main.tsx` loads the prototype with `React.lazy`. The build
  emits a separate 12 kB chunk.
- The mock images and `docs/design/tonight-mock-prompts.md` keep 13.7 g,
  because they record the exact generation inputs.
- The branch adds 2148 lines by the gate count. This exceeds the 1000-line
  definition of done. The fix does not change that.

A Sonnet writer made the fix through `dev_supervisor`. Opus reviewed it.

## 2026-10-16 — Tonight prototype evaluation: follow-up

This entry adds to the previous entry. The build emits
`TonightPrototype-*.js` as a 12.15 kB chunk. The 2148 added lines also
exceed the 150-line pull request rule. Publication needs the planned stack.

The evaluation records these items and does not change them:

- `togglePantry` clears all shopping checks, also for lines that the
  change does not touch. A code comment states this as intent.
- `BudgetPanel` shows the status for the last valid cap while the draft is
  invalid. The design doc states this as intent.
- `MealPhoto` resets `failed` in an effect. A stale fallback can show for
  one render after `src` changes.
- The empty shopping view has two `role="status"` regions.
- `.tonight-primary:hover` uses the literal `#124a37`, not a token.
- No test covers the lazy branch of `main.tsx`.
- The `toContain("590")` and `toContain("750")` assertions match any
  digits in the page text.

The Opus review returned REQUEST_CHANGES on `1bb4c38` for an unbacked doc
claim. It returned APPROVE on `a68c5d1` and `9c284ab`.

## 2026-10-16 — Tonight test tighten

This entry closes the last two items of the previous entry.

- The meal-switch test reads the kcal value from the "Nutrition per serving"
  region and asserts `590` and `750` exactly.
- `frontend/src/rootView.tsx` holds the root selection. `main.tsx` renders
  `selectRoot(window.location.pathname)`. Behavior does not change. The
  build still emits `TonightPrototype-*.js` as a separate 12.15 kB chunk.
- `frontend/src/rootView.test.tsx` checks that `/prototype` renders nothing
  first and then resolves the lazy component. It also checks `/prototype/`
  and `/`.
- The synchronous check holds only in the first test of that file. Later
  tests get the cached module. Vitest isolates modules per test file.

A Sonnet writer made the change through `dev_supervisor` in one implement
run and one repair run. The gates passed with 23 lines. The Opus review
returned APPROVE on `cbdb560`. Usage: implement 48017 input and 3002 output
tokens, repair 26219 and 886, review 21337 and 1358.

## 2026-10-16 — Tonight Plan page

The owner asked for one page that shows every planned meal, its servings,
and each grocery item. The loop `tonight-plan-page` replaced the single-meal
Tonight screen on `/prototype` with a Plan page. The stack is
`claude/tonight-plan-page-01` to `-06`. Item 01 stacks on
`codex/impeccable-young-adult-mocks` at `07aec4f`.

| Item | Head | Work | Gate lines | Review |
| --- | --- | --- | --- | --- |
| 01 | `779cc4a` | Multi-meal plan model | 217 | APPROVE, round 1 |
| 02 | `b0dcd44` | Plan page with meal picker and meal cards | 249 | APPROVE, round 1 |
| 03 | `b322530` | Summary and combined shopping list | 190 | APPROVE, round 1 |
| 04 | `141ff8d` | Ingredient "Already at home" toggles and cleanup | 84 | APPROVE, round 1 |
| 05 | `11ff7d5` | Pinned bar, two columns, and name filter | 163 | APPROVE, round 3 |
| 06 | this item | Wiki, phase page, run guide, and DESIGN.md | prose | Fable review |

- The plan sums each ingredient across the meals before it rounds to whole
  packages. Egg fried rice and chickpea curry at 2 servings each cost $17.91
  together and $22.08 apart.
- There is no per-meal dollar cost. Shared packages make per-meal costs sum
  to more than the total.
- An ingredient toggle on a card marks the item at home in the one global
  pantry. The item stays in the nutrition. This is the owner's choice.
- The frontend suite grew from 521 to 561 tests. Each gate run passed lint,
  test, and build.
- Item 05 needed three review rounds. Round 1 found a missing WebKit marker
  rule. The coordinator then changed the desktop nav from `order: -1` to a
  sticky bottom row, to keep the visual order and the tab order equal.
  Round 2 found that the sticky edges covered focused controls. The
  coordinator's contract change caused that, not the writer.
- The coordinator checked each item from 02 in a real browser at 375 px and,
  for item 05, at 1200 x 850.

Not verified: a screen-reader run, the WebKit marker in Safari, and 320 px
with 200% text. Open items: the filter's empty result is not announced
(4.1.3), and the phone scroll padding can be too small at 200% text (2.4.11).

Usage, all items: writer 1,715,142 input and 92,716 output tokens over 13
runs. Review 800,708 input and 37,631 output tokens over 7 runs. The
coordinator transcript recorded 39,938,400 input and 79,421 output tokens.
Correction: the coordinator output total is 79,419 tokens.

## 2026-10-16 — Tonight prototype stack to main

A five-item stack brings `codex/impeccable-young-adult-mocks` at `f81188d`
into `main` at `43c46a7`. Each item copies its files from `f81188d`, so no
commit from #446 to #451 is replayed. The
[phase page](phases/tonight-prototype.md#main-stack) holds the item table.

- Order: model, styles and photos, UI and route, design docs, wiki. The
  styles come before the UI, because the UI imports the stylesheet and the
  two together exceed 1000 lines.
- `main` already had a root `DESIGN.md` for the `/` application, so the
  prototype design system moved to `docs/design/tonight-design.md`.
- This log keeps every `main` entry unchanged and orders all entries by
  date.
- Fixes: the empty filter result now leads the one atomic status (4.1.3).
  The canvas scroll padding follows the measured pinned bar (2.4.11). The
  unused `.tonight-primary` rules are gone. The design system no longer
  names a primary button. The phase page no longer says browser testing is
  paused.
- The coordinator found that nginx answered `/prototype` with a redirect to
  the container port and `/prototype/` with `403`. Item 03 rewrites both
  paths to `index.html`.
- The Playwright suite passed 16 of 16 on the item 03 head.

Not verified: a screen-reader run and Safari. At 320 px with 200% text, the
"Remove" button text wraps one letter per line.

## 2026-10-19 — Feature map

#457 adds [docs/FEATURE_MAP.md](../docs/FEATURE_MAP.md). It records every
built feature on `main` at `285b1f3d`, the layer that owns it, the five
request paths and the two parts no path reaches, the data model, the
providers, the evaluation harness, the workflow, the open work, and a
file index. The senior wrote the prose. The Opus review returned
`REQUEST_CHANGES` three times and `APPROVE` on `7fa44036`. The rounds
corrected the status of four tooling rows, the Plaid decision citation,
a table count, and open-work rows that named files absent from `main`.
The gates found no checks for a prose-only diff. The merge commit is
`f4c6d61e`.

## 2026-10-28 — PR 460 efficiency: Bedrock workflow

The local update returns accepted plan batches and valid budget-only batches
without a final model call. A simple accepted plan uses one provider call
instead of two. The loop finishes the complete tool batch before it selects
the response. Error and correction paths remain active.

Terminal tool results reach evaluation capture without a billed follow-up.
Cache-read and cache-write counts survive API decoding and capture. A cache
total stays unknown when any contributing turn omits or invalidates it.
The loop builds tool specifications once per chat run.

Sol wrote item 01 at high effort. Luna high approved `4e0c26f2`.
The gates passed with 9387 backend tests passed and one skipped. Frontend
checks passed. The coordinator ran 83 focused checks on that SHA; all passed.
Four new regression checks failed against the original PR source, as expected.
Initial gates found two format issues and eleven obsolete fixture assumptions.
Scoped repairs fixed those failures before review. One extra narrow fixture
repair needed coordinator authorization.

## 2026-10-28 — PR 460 efficiency: frontend state and previews

Reply metadata and seen job IDs follow the bounded transcript. A new chat
rejects late completions. Meal previews reuse price calculations while draft
text and polling state change. Budget fit and callbacks remain current.
An ordinary add preview aggregates the plan twice instead of four times.

Sol wrote item 03 at medium effort. Luna high approved `42de9adf`.
Frontend lint, build, and all 703 tests passed. Three new behavior checks
failed against the original PR source, as expected. The local Node probe
kept the same 666-cent add preview. A batch of 24 previews took about
0.072 ms before and 0.040 ms after warm-up. These figures exclude React,
the DOM, the network, and Bedrock. They do not measure full application latency.
Two earlier writer attempts made no edits because of assignment wording.
The corrected assignment completed with the same writer.

Both preview measurements use warmed code. The comparison is between the
original and updated implementations.

## 2026-10-28 — PR 460 efficiency: catalog discovery

The shared chat loop uses `find_catalog_meals` for meal-type requests.
The tool intersects validated terms, diet, and exact ingredient exclusions.
It returns up to three supported choices in catalog order. Server text owns
the meal names and caveats. Discovery does not fabricate a priced plan.

Prompt and serialized tool definitions decreased from 9503 to 7902 characters.
The matching-meal fixture uses one provider call and no planner revision or
plan evidence. The coordinator ran 144 catalog checks and eight ordered
revision checks. All passed on their recorded heads.

Sol wrote item 02 at medium effort. Luna high approved `a21b15b5`.
The full gates passed with 9541 backend tests passed and one skipped.
The first full run found three style errors and 42 failures from a fixture
that required two tools. Scoped repairs fixed those failures. The fixture
now checks all three tool names.

The first review exposed ambiguous wording about order independence.
Planner calls remain ordered revisions. A later invalid revision clears the
current plan; a later over-budget revision stays unaccepted. Earlier evidence
remains persisted and traced. Six new cases cover discovery before, between,
and after those revisions. No production logic changed for this clarification.

At item completion, the CLI ledger reports 11907624 input tokens and 115123
output tokens across items 01-03. Summed CLI run time is 3095.564 seconds.
This is not wall-clock time or a dollar cost. The record includes repeated
input as reported by each CLI. Coordinator and native junior token usage is
unavailable. The final integration review follows this checkpoint in the
shared usage ledger.

These results cover local source and deterministic providers. Live Bedrock
tool selection, latency, and cache-hit rates remain unmeasured for this update.

## 2026-10-29 — Catalog meal photos

Generated the missing 37 meal photos with the built-in image generator.
The catalog now maps all 40 meals to unique local WebP files. The three
existing photos remain unchanged. Each new image has a prompt sidecar.
The photos use the catalog ingredients and a consistent ceramic-table style.

All 40 files passed WebP validation at 1200 by 900 pixels. The full set uses
5218628 bytes. The 37 new files use 4736220 bytes. The meal photo component
uses native lazy loading, asynchronous decoding, and explicit dimensions.

Playwright checked the local prototype at 1440 by 1000 and 390 by 844.
All 40 desktop catalog photos decoded. Search and meal selection showed the
correct Salsa rice bowls and Overnight oats photos. The mobile document
width stayed at 390 pixels. The desktop check recorded no console errors,
failed requests, or framework overlay. These checks cover Chromium only.
The Browser plugin was not available, so the coordinator used Playwright CLI.

Luna xhigh wrote the image mapping, photo attributes, and existing photo
assertion updates through the supervisor. Two writer runs reported 660777
input tokens, 11741 output tokens, and 168.557 seconds of CLI run time.
Independent review follows the committed-head gates. Image-generation token
usage and dollar cost are unavailable.

## 2026-10-29 — PR 460 graph refresh

Refreshed the local Graphify graph for the PR 460 work at `7a257d2`.
The baseline graph came from the main checkout at `285b1f3`. The refresh
processed 149 changed or previously unindexed files: 85 source and metadata
files, 13 documents, and 51 images. All 40 catalog photos are included.

The graph covers `run_chat` terminal batches, catalog discovery, cache usage,
frontend plan previews, and all 40 `PHOTOS` mappings. The refresh preserved
412 history nodes after checking that the old log was an exact prefix.

Integrity checks found no dangling or missing endpoints and no collapsed
edges. The 55 existing self-loops remain unchanged. The HTML graph uses a
community view because the graph has more than 5000 nodes. Outputs remain
local and ignored under `graphify-out/`.

Semantic token usage and dollar cost are unavailable. AST extraction uses
no LLM. The graph refresh does not merge or deploy PR 460.

## 2026-10-30 — PR 460: conversation batches, grounding fix, Instacart retired

Two live Nova 2 Lite batches ran on `conversation-eval-v1` (12 scenarios,
3 repeats, 66 turns), each with owner approval. At `95cfbea` the validator
accepted 9 of 36 prose replies (0.25). At `cec2719` it accepted 8 of 33
(0.24). p50 latency was 4.6 s and 3.9 s, so streaming is not needed. Cost
was USD 0.0057 and 0.0052 per turn. The records hold hashes, not reply text.

A 14-turn diagnostic printed rejected replies to the terminal only. It
found 3 model errors, 1 validator gap, 2 rejections by design, and 1 echo of
the user's words. p6-01 binds a direction word to an unsigned change
("2.5 g more fat" matches +2.5 g). p6-02 added prose rules to the system
prompt. The second batch showed no gain, and C11 turn 1 called the planner
in 3 of 3 repeats, so the owner reverted p6-02 at `6fcd898`.

[Decision 0023](decisions/0023-retire-instacart-adapter.md) retires the
Instacart adapter and keeps the frozen `grocery-eval-v1` suite. The handoff
routes, the frontend handoff controls, `instacart_key_file`, the
`instacart_configured` flag, and the HTTP client are gone. The handoff
services stay with the frozen suite as their only caller. The estimate
notice still names Instacart; a later item changes it after the owner
approves new wording.

Gates on the stack: backend 11,048 passed; frontend lint, tests, and build
passed. `claude-opus-5-5` approved each code item on its reviewed head.
Grounding stays near 25% and needs a different design.

[Decision 0024](decisions/0024-store-neutral-estimate-notice.md) sets the
notice to "Estimated from the demo price catalog. Store prices,
availability, taxes, delivery fees, and tips are not verified." The
benchmark corpus becomes `grocery-eval-v1.1` with the same 30 scenarios and
138 slots. The corpus hash and the baseline system prompt hash change; the
chat `SYSTEM_PROMPT` and the conversation corpus do not. Archived results
and course evidence are unchanged. Gates at `28ff010`: backend 11,050
passed; frontend lint, tests, and build passed.

A paid probe (22 turns, about USD 0.25; reply text deleted) classified 9
rejections: 3 correct changes stated with a verb before the number, 2
computed numbers, 2 numbers reused from history, and 2 user echoes. Nova 2
Lite followed neither server-rendered output shape (placeholders 1 of 9,
a `final_answer` tool 1 of 9), so the design note
`docs/design/grounding-redesign.md` rejects that design for this model.
p9-01 binds a direction verb before a number to a signed delta. A batch at
`b808dfb` accepted 13 of 32 prose replies (0.41), up from 9 of 36.

[Decision 0025](decisions/0025-medical-claims-and-bedrock-guardrail.md)
adds two layers against medical advice. The validator fails a model reply
that names a health condition (`medical_claim`), wherever the term appears.
An optional Bedrock guardrail with four denied topics is defined in the CDK
stack and wired into Converse behind two settings; it stays off until the
owner deploys it. Gates at `a7e98ce`: backend 11,111 passed; CDK tests,
ruff, and mypy passed.

## 2026-10-31: Bind nutrition claims to their nutrient

The local fix on `codex/fix-nutrient-grounding` follows the PR 460 review
at `d15cea3de026ef00a3d14ac6cc4a01c3d5b8e5a3`. Nutrition facts now keep
protein, carbohydrate, and fat separate through unit conversion and signed
changes. A number from another nutrient, note, ingredient quantity, or
serving count cannot ground a supported nutrition claim. Unsupported or
ambiguous nutrition wording uses the existing server answer.

The chatbot keeps free-text replies and the same model-call count. The
fake-provider regression rejects the false claim of 23 g fat in chicken
breast while accepting the matching protein and fat claims. Rejected prose
stays out of the public result. The focused suite passed 562 tests with
one existing Starlette/httpx deprecation warning. Terra checked 40 additional
adversarial cases with in-memory probes; all matched their expected outcome.
These checks do not prove food identity or serving-basis attribution in
arbitrary prose. They make no live Bedrock or deployment claim.

Sol wrote the change at high effort through the supervisor. Writer usage
for `nutrient-grounding-01`: three runs, 1267.704 seconds, 3195584 input
tokens, and 48359 output tokens. These are supervisor counts, not a charge
estimate. Native-agent token counts are unavailable. Gate and independent
review records use the committed SHA. The loop record holds later review
usage. No push or merge is authorized for this item.

The initial gate at `de42f8b1` failed strict mypy because two variable
names held both regex matches and integer offsets. That run also skipped
238 tests without the required database setup. A later compiler-only
repair gives the label variables distinct names. Strict mypy then passed
for all 186 source files. The coordinator runs final gates through the
isolated PostgreSQL script with `FEWIA_REQUIRE_DB=1`.
Writer totals after this repair: four runs, 1293.748 seconds, 3298795 input
tokens, and 49305 output tokens. These totals supersede the three-run
writer snapshot above and exclude the later independent review.

Luna reviewed `9e0d2ee0` at high effort and requested changes. An ambiguous
comma phrase, such as "14 g, protein", could use an ingredient quantity
through the generic fallback. The next repair rejects these phrases and
checks coordinated alternatives against their nutrient. Clear ingredient
clauses and the existing deferred-addition wording still pass.
The focused suite then passed 596 tests. Strict mypy, Ruff, and formatting
checks passed. Terra replayed 51 adversarial and positive cases; all
matched their expected outcome. Full gates and the next independent
review use the later committed SHA.
Writer totals after this repair: five runs, 1594.440 seconds, 3608015 input
tokens, and 60611 output tokens. The first Luna review used 196347 input
tokens and 7354 output tokens. The loop record holds later review usage.

Luna reviewed `c19c5f2` and found that a prefix label could ignore a
material noun after the amount. The next repair rejects noun-qualified
claims such as "Protein is 14 g of flour". The parser accepts a bounded
set of macro continuations, basis phrases, numeric parentheses, USDA
citations, and energy clauses. Citation IDs and calorie amounts still
need independent numeric evidence.

The first compatibility check passed 708 tests and failed four existing
forms. A follow-up repair restored the USDA citation and energy-clause
forms. Three new negative assertions then failed because they omitted the
existing plus sign in the reported amount. The writer corrected those
assertions. The final focused suite passed 738 tests with one existing
Starlette/httpx warning. Ruff checks, formatting, and strict mypy passed.
Terra checked 91 adversarial and positive cases before the final commit;
all matched their expected outcome. The final gates and review record
name the later committed SHA.

Writer totals before the third review: seven runs, 1997.807 seconds,
4229873 input tokens, and 78686 output tokens. The first two Luna reviews
used 459615 input tokens and 13962 output tokens. The loop record holds
the final review usage. These checks use fake providers and local data.
They make no live Bedrock or deployment claim.

## 2026-10-31: Correct USDA diet flags and first-meal proposals

Five bundled pork or beef bean foods inherited vegan and vegetarian flags
from their USDA category. The classifier now uses the full description
before name shortening. Explicit animal ingredients override category
defaults. Bounded plant phrases keep soy yogurt and soy curd cheese from
being treated as dairy. Uncertain mixtures fail conservatively. These
rules cannot resolve unlisted ingredients or certify cross-contact safety.

Adding the first meal to an empty saved plan raised a validation error.
The proposal preview now represents its empty before side with empty
meals and nutrition, and a complete zero-cost estimate. The effective cap
still lowers the available budget. Normal grocery requests still require
a meal. Invalid operations store nothing. The saved base stays immutable.

The item at `b57c4553` passed 11,710 backend tests, with one existing skip
and warning. Ruff, formatting, and strict mypy passed. Root probes passed
31 cases. Restoring the original production files made five diet cases
and eight first-meal cases fail. Luna high approved the exact item SHA.
The integration carries the reviewed patch in `c3644288`.

## 2026-10-31: Preserve the plan across sign-in and proposal Apply

The Kroger sign-in navigation discarded the prototype's local state.
Connect now saves and verifies a bounded session checkpoint before leaving.
Known return markers restore meals, pantry, shopping checks, view, and the
budget draft with its last valid cents. Invalid drafts retain their error.
Storage failure prevents navigation or shows a bounded restore error.
Strict validation rejects stale, malformed, oversized, or unknown state.
Restoration reads without consuming during initialization, then consumes
after mount. The checkpoint holds no auth, provider, transcript, or server
revision data. The existing path saves the restored plan as a fresh revision.

Proposal previews inherit the saved cap; proposal operations cannot change
it. Applying a preview now keeps the current local budget fields while
updating meals and pantry. The proposal card no longer advertises an
inherited cap difference as an operation. Generic snapshot application
keeps its existing behavior.

The item at `cdef7653` passed 231 focused tests and the frontend gates.
Root's component replay passed 16 cases. Restoring only the original
callers made 14 fail; two positive controls passed. The initial failure
injection checks reported 227 passed and four failed. A supervised test
repair replaced ineffective Storage spies with an explicit test double.
Luna high approved the exact item SHA. The integration carries the patch
in `e2e3f7aa`. The original browser baseline reproduced both reported bugs.
Final browser checks use the combined integration revision.

## 2026-10-31: Keep cart uncertainty and quote character limits consistent

A Kroger cart response of HTTP 500 became a safely retryable API 503.
Every post-send server error now uses the existing unconfirmed outcome.
The API returns 504 and the UI asks the user to check the cart before an
explicit retry. The client never retries the mutation automatically.
Pre-send failures and provider read failures keep their existing behavior.

The backend limits quote text by Unicode code points. The frontend used
UTF-16 length and rejected valid emoji text with the whole chat result.
Quote text now uses the same 160-code-point bound. Exact quote fields,
numeric checks, and optional empty or null values keep their contracts.

The item at `5d4fe84c` passed 11,494 backend tests, with one existing skip
and warning, plus the frontend gates. Root's cart matrix passed 23 cases.
Original production files made the cart-500 regression and all five
Unicode field regressions fail. Luna high approved the exact item SHA.
The integration carries the reviewed patch in `91a17169`.

The initial backend and retailer gate commands omitted the isolated
database wrapper and its URL exports. Each reported 238 fixture errors.
The corrected wrapper runs passed on the same code SHAs. No source repair
was needed for that setup error. A frontend formatter added unrelated line
wrapping. A structural TypeScript comparison confirmed that the quote
parser's only behavior change is code-point counting.

Sol high wrote all three items through the supervisor. Before the final
combined review, eight writer runs used 6,399,890 input tokens and 85,730
output tokens. Three Luna reviews used 640,418 input and 9,777 output
tokens. Summed model-run time was 1,941.610 seconds. These are supervisor
counts, not a charge estimate; native-agent usage is unavailable. The loop
record holds the final combined review usage and verification evidence.
All original and integration commits passed the normal gitleaks hook.
No live provider, hosted CI, deployment, or merge claim is made.

## 2026-10-31: Fix five defects from the PR 460 review

A review of PR 460 at `63793ad5` found eight defects. This entry records
the five that are fixed here. The nutrient-validator fixes (defects 1 to
3) follow in a later entry.

- **Guardrail version (pf-05).** The guardrail version description is now
  `policy <digest>`, a SHA-256 prefix over the topic and filter config and
  the blocked messages. A policy edit publishes a new version on deploy.
- **Guardrail input and history (pf-04).** Only the user's own message
  block goes in `guardContent`. A blocked turn and its decline stay out of
  the chat history that later turns send. A decline carries no proposal.
  The backend accepts only a numbered guardrail version.
- **Kroger token rejection (pf-06).** A refresh 400 or 401 with
  `invalid_grant`, or a cart-add 401, deletes the stored tokens and answers
  as not connected. Any other refresh 400 or 401, such as
  `invalid_client`, keeps the tokens and answers 503.
- **Kroger sign-in flow (pf-03).** The page owns the `?kroger` return
  marker and shows its line once. A failed plan save warns once, clears
  any older checkpoint, and then lets sign-in continue. The Plan cap input
  has a 256-character limit.
- **USDA diet flags (pf-02).** Preparations that usually hold egg, milk,
  butter, or lard are not vegan. Rennet cheeses and lard-risk foods are not
  vegetarian. A test covers each term and pins four plain staples.

Each item passed the gates with a dedicated PostgreSQL. The review model
(`claude-opus-5-5`) approved each head: pf-05 `8360c334`, pf-04
`42b63b9c`, pf-06 `678c8e95`, pf-03 `711537b0`, and pf-02 `080e69df`. The
combined stack passed 11,815 backend tests with 245 added code lines.
Writers were `claude-sonnet-5-5` through the supervisor. No live provider
call, deployment, or merge claim is made.

## 2026-10-31: Fix the nutrient-validator defects from the PR 460 review

This entry records defects 1 to 3 of the PR 460 review at `63793ad5`.

- **Nutrient binding (pf-01).** A label binds a number only on its own
  line, and an unknown word before a label unbinds it. "changes by N" and
  "<label> by N" need a sign. A "from X to Y" change must read a recorded
  pair, its signed delta, and a direction that agrees.
- **Validator cost (pf-01).** A reply over 1,200 characters fails before
  the scan. The scan is linear: an adversarial reply takes about 2 ms.
- **Basis and side (pf-07).** Each nutrition and energy fact records its
  basis and its before or after side. A basis phrase after a claim, and the
  basis of a from-to pair, MUST match the fact.

The review model (`claude-opus-5-5`) approved `b70c1da4`.
The tier L probes caught 16 of 16 mutations. On 62 sample replies, no
false claim passes that the merge base rejects. The design doc
`docs/design/grounding-redesign.md` lists the open shapes that still pass
and the true claims that now fail. Writers were `claude-sonnet-5-5`
through the supervisor. No live provider call, deployment, or merge claim
is made.

## 2026-10-31: Plan meal search by type and fix the fallback

`docs/design/meal-search.md` answers the open PR 460 question on meal
types. Neither store option fixes the defect. Types MUST be hard filters
on tags that code computes, and a type that the system cannot check MUST
fail closed. The plan has nine items.

- **Item 1 (meal-search-01).** On a meal-type request with no catalog
  search, the fallback names no example meals. The system prompt drops a
  rule that the model could not follow and sends meal types to
  `search_meals`.

The review model (`claude-opus-5-5`) approved `54cd4494`. The backend
gates passed (11,989 tests) with 56 added code lines. Whether Nova calls
`search_meals` on the new prompt sentence is not measured. No live
provider call is made.

## 2026-10-31: Build meal search by type, items 2 to 8b

These items build `docs/design/meal-search.md` on one stack branch,
`claude/meal-search-stack`, for one pull request.

- **02.** Every meal type in a search is a hard AND filter. With zero
  results, the search drops text words, never a type. The reply shows only
  the caveats of the applied types.
- **06.** Each ingredient states `contains_gluten`; unknown swap foods
  pass True. The meal tags, diets, and thresholds enter `catalog_hash`.
- **03.** `search_meals` takes typed `tags` (five types that are not
  ingredients). A diet label that the catalog cannot check returns
  `unsupported_facet` and names the types it can check. The agent maps
  "meat" and "carnivore" to chicken, as the meal picker does.
- **08.** The search returns `total_matches` and takes `offset`.
- **04, 05.** The chat result carries checked `choices`, and the chat
  shows meal cards for them.
- **08b.** The result stores `next_search`; the next turn checks it and
  puts it in the model context as `previous_search`, so "more" continues
  the same search.
- **07.** The conversation suite is `conversation-eval-v1.1` with six
  meal-type scenarios, C13 to C18. Every gold value comes from the tool.

The review model (`claude-opus-5-5`) approved each item head. Items 02
and 03 ran at tier L; the probes caught every mutation except one that
cannot change a result. No live Nova batch ran.

## 2026-11-01: Repair PR 469 mixed-result cards

Luna at `xhigh` wrote item 03 on the PR 469 repair branch.
Checked search choices now supply cards for planned and needs-revision replies.
The request-meal fallback keeps its original servings when choices are absent.
At `67e5f021`, 69 focused tests and all frontend gates passed.
Four new assertions failed against the original source.
Sol independently approved that item. The browser showed all three egg cards
and added Egg fried rice. Mobile overflow was zero, with no page errors.

## 2026-11-01: Restore PR 469 omnivore search

Luna at `xhigh` wrote item 04. Omnivore-only queries search the catalog.
Canonical cursors retain that intent and preserve explicit filters.
At `a05aa4f8`, 133 focused tests and all backend gates passed:
12,093 tests passed, one skipped, and one warning.
Five new cases failed against the original source.
Sol independently approved the item. The full traversal visits all forty recipes once.

## 2026-11-01: Strengthen PR 469 conversation evaluation

Terra at `xhigh` wrote item 02. The conversation corpus is v1.2.
C18 requires the gluten ingredient constraint. C16 checks search pages across a budget turn.
The runner validates each result cursor before passing it to the next turn.
The separate frozen grocery corpus stays unchanged.
At `9c1b22cb`, 108 focused tests and all backend gates passed:
12,097 tests passed, one skipped, and one warning.
Luna independently approved the item. Reverting the runner failed three cursor tests;
restoring the old C18 gold failed both wrong-query tests.
The initial gate found one formatting error; the corrected commit passed all gates.

The CLI ledger for items 02, 03, and 04 records 4,468,457 input tokens,
57,628 output tokens, and 509.017 seconds across writers and item reviews.
These counters do not include native coordination or the later combined review.
The owner selected the three writer models and permitted `xhigh`.
Terra used the documented temporary model registry. No global setting changed.

## 2026-11-01: Preserve PR 469 checked search continuation

Sol at `xhigh` wrote item 01 at `7ad40b15`.
Pure continuation uses the complete checked cursor before tool history and dispatch.
Ordinary replies retain it. Exhausted searches and explicit modifiers cannot revive it.
Cursorless searches return neutral text. Stored cursor restoration returns a checked copy.
The isolated focused suite passed 749 tests, with one warning.
Ruff, formatting, and strict mypy passed.
The first full gate found one stale context instruction assertion outside the owned files;
the other 12,383 backend tests passed, with one skip and one warning.
In disposable checks, the old loop failed 124 continuation cases and ten retention cases.
Removing only modifier invalidation failed 112 cases.

## 2026-11-01: Correct the PR 469 modifier test fixture

Item 05 corrects a starting search fixture after the junior's two repair rounds closed.
Astra diagnosed the unsupported `meals` query. Luna at `xhigh` changed only that
starting parameter to `gluten free`, which the coordinator verified has 28 matches.
The chicken variant and all assertions remain. The intentionally suppressed model query stays unchanged.
The earlier fixture failures used unknown beef, a supported keto alias, and a query with no search terms.
The final 749-test focused run includes the corrected starting fixture.

## 2026-11-01: Align the PR 469 job context assertion

Luna at `xhigh` wrote item 06. The job-handler test now expects the deliberate
explicit-more instruction. Its exact-value assertion and other checks remain.
The affected test, Ruff, and formatting passed.
The integrated source passes eleven deterministic probes for paging, fallback,
exhaustion, modifiers, omnivore search, and the two gluten-gold counterexamples.
The repair record is `docs/reviews/pr-469-repairs.md`.

Before the combined review, the six item ledgers record 8,411,498 input tokens,
106,704 output tokens, and 1,672.462 summed CLI seconds.
These counters include writers and item reviews. They exclude native coordination
and the later combined review; the loop ledger records that final review separately.
The owner approved six additional Nova chat turns after local checks.
Publication and merge remain outside this local repair authorization.

## 2026-11-01: Clear the PR 469 cursor for a new meal type

A probe after the first combined approval found another stale-state case.
A chicken search, a no-tool `Find vegan meals` reply, and `more` could return chicken.
Item 07 clears the cursor for explicit supported type requests, including bare and
combined types. Budget questions and ordinary reads retain the cursor.
Sol at `xhigh` wrote the four scoped files. The supervisor stopped at exit 130 after
the planned edits; its checkpoint remains. Usage counters are unknown.
The focused run passed 744 tests. Ruff, formatting, and strict mypy passed.
Commit `c8a09acacf8db01aedd66e93c567efb34ddc0ada` passed the secret hook and
isolated backend gates: 12,484 passed, one skipped, one warning.
Integration commit `5d18b53d` passed all nine new cursor probes and the earlier eleven probes.
Before this patch, five new-request probes failed while four ordinary-read probes passed.
The six additional live turns used `0c18c563`; the new guard has no live-call evidence.

## 2026-11-01: Prepare the Codex repair publication for PR 469

The owner authorized publication to PR 469 and verification of its hosted checks.
The PR MUST remain open and unmerged.
Repair revision `7b5d7b44` passed the integrated gates: 12,484 backend tests,
one skip, one warning, and frontend lint, tests, and build.
Astra approved that revision. Twenty behavior probes and 93 fixture turns passed.
The publication summary credits OpenAI Codex with the repository's existing
`Co-authored-by` trailer. GitHub resolves that identity to `codex`.
The summary changes only this log. Hosted CI remains unverified until publication.

## 2026-11-01: Repair round 1 and 2 on PR 469, and the first live conversation-eval-v1.3 batch

Six read-only checks and the review found defects at `9460929c`. The review returned REQUEST_CHANGES.
Repair round 1 adds a search identity rule: a search with the cursor's filters runs the cursor, and any other search starts at offset 0.
It also stops a saved cursor from marking a turn as a meal-type turn. A clarification without choices shows no cards.
The conversation suite moves to `conversation-eval-v1.3`, with literal `total_matches` golds, pinned reference pages, manifest identity, and a per-scenario pass rate.
Repair round 2 treats a search that drops words as a new search.
Writers were `claude-sonnet-5-5` through `dev_supervisor`. The review model was `claude-opus-5-5`.
Head `b5032245` passed the gates (12,550 backend tests, frontend lint, tests, and build, 677 lines) and got APPROVE.

The owner renewed the Bedrock session and approved a live batch.
The batch ran 93 of 93 turns on Nova 2 Lite in `us-east-1` at `b5032245`. Artifacts are in `eval/results/artifacts/conversation-20261101/`.
Tools passed 79 of 93, outcome 91 of 93, and gold 67 of 93. The scenario pass rate is 35 of 54 repeats.
The meal-search scenarios C13 to C18 passed tools and outcome 27 of 27 and gold 23 of 27. C16 passed every repeat.
C17 failed every repeat: Nova sent "dairy" as an exclusion once and switched to `diet: "vegan"` twice, so no search returned `unsupported_facet`.
Grounding passed 9 of 39 prose attempts with 91 unsupported numbers, in the range of the earlier batches.
Latency was 3,145 ms at p50 and 8,227 ms at p95. Cost was USD 0.004677 per turn.

## 2026-11-01: Add the dairy-free ingredients type and run conversation-eval-v1.4 live

The owner decided that dairy-free MUST NOT map to vegan, because a dairy-free person can eat meat or fish.
Item 10 adds `dairy_free_ingredients` from a fail-closed allowlist of the 22 catalog ingredients. Swap foods count as dairy.
The owner raised the prompt and tools budget from 16,500 to 17,000 characters for this item.
Head `f21f8980` passed the gates (12,577 backend tests, 834 lines) and got APPROVE from `claude-opus-5-5`.

The owner renewed the Bedrock session and approved a live batch of `conversation-eval-v1.4`.
The batch ran 96 of 96 turns on Nova 2 Lite in `us-east-1` at `f21f8980`. Artifacts are in `eval/results/artifacts/conversation-20261101b/`.
Tools passed 86 of 96, outcome 93 of 96, and gold 78 of 96. The scenario pass rate is 40 of 57 repeats.
The meal-search scenarios C13 to C19 passed tools and outcome 30 of 30 and gold 29 of 30.
C17 (paleo) returned `unsupported_facet` in every repeat. C19 (dairy-free) returned all 40 meals, chicken first, in every repeat.
C14 (keto) failed one repeat with `no_match`, as in the v1.3 batch.
Grounding passed 13 of 43 prose attempts with 77 unsupported numbers.
Latency was 3,151 ms at p50 and 11,425 ms at p95. Cost was USD 0.004760 per turn.

## 2026-11-01: Honor explicit search restarts on PR 469

The owner authorized the three follow-up repairs, Codex attribution, publication,
and hosted CI verification. The PR MUST remain unmerged.
Sol at `xhigh` wrote the restart classifier and runtime changes through the supervisor.
Restart uses the active search filters and limit at offset zero. A no-tool reply
keeps that first page pending. A supported new type still starts its own search.
Native commit `281ed233` passed 923 focused tests and isolated backend gates:
12,705 passed, one skipped, one warning. Gitleaks passed.
Integration commit `b15ab407` carries the same repair and Codex attribution.
The root probes cover wrong offsets, omitted restrictions, frontend prefixes,
and no-tool restart followed by more.

## 2026-11-01: Canonicalize equivalent search identities on PR 469

Terra at `xhigh` wrote the identity changes through the supervisor and its external model registry.
Conjunctive query words share an identity across ordering, duplicates, and stems.
Real filter differences remain. Unknown-only searches cannot reuse an unrestricted cursor.
The first candidate, `65b1f3fa`, passed its gates but collided with an unknown-only query.
The root probe caught that regression. A same-writer repair produced `3345a802`.
That commit passed 156 focused tests and isolated backend gates:
12,586 passed, one skipped, one warning. Gitleaks passed.
Integration commit `a542d4db` combines the two native commits with Codex attribution.
The combined root probes preserve both explicit restart and normal continuation.

## 2026-11-01: Complete the PR 469 restart and dairy follow-ups

The root probe found that the restart classifier missed supported rice/onion queries.
The coordinator added the checked identity dependency to the restart worktree.
The reversed-word runtime assertions remain. Newly incorrect celiac rejection
fixtures now use verified unsupported paleo. The catalog's celiac alias remains unchanged.
The wrong-brief attempt stopped before the corrected launch; its token count is unknown.
The final restart follow-up, `c4378a68`, passed 1,034 focused tests and static checks.
Integration commit `988910f4` carries that four-file delta with Codex attribution.

Luna at `xhigh` wrote the initial dairy guard and tests. After two failed I001
repairs, the native junior stopped. Astra at `xhigh` diagnosed the import rule.
The coordinator escalated to Sol at `xhigh`, the next compatible writer.
The format-only fix preserved every assertion. Sol then covered plural absence
and quantified free-of/from claims, while preserving partial not-all statements.
Native commit `0c7d79f5` passed 557 focused tests and isolated backend gates:
12,705 passed, one skipped, one warning. Gitleaks passed.
Integration commit `de6a5893` combines the dairy changes with Codex attribution.
All 37 root integration probes pass. The same pack fails 19 cases on `6cd6554e`.
The remaining 18 baseline controls pass.

Before the final independent review, recorded writer runs total 7,525,946 input
tokens, 119,200 output tokens, and 2,106.968 summed CLI seconds.
Coverage is partial: one interrupted run lacks token counts. Native coordination
counts are unavailable. These totals are not complete cost or wall-clock time.
The loop ledger records the later review separately. No new paid provider calls ran.

## 2026-11-01: Preserve normalized named-facet restarts on PR 469

Astra returned REQUEST_CHANGES on `4abf5cd2`. The coordinator reproduced both findings.
A named gluten-free restart dropped vegetarian, exclusion, threshold, cap and page-size restrictions.
Its no-tool path cleared the pending cursor. Query normalization had moved facets into tags.
Sol at `xhigh` repaired the bounded facet comparison through the supervisor.
Native commit `406b162d` passed 1,190 focused tests and isolated backend gates:
13,109 passed, one skipped, one warning. Ruff and strict mypy passed. Gitleaks passed.
Integration commit `9c7eecb3` carries the repair with Codex attribution.
Tests retain true new-facet and new-word replacement, aliases, prefixes and unknown-query controls.

## 2026-11-01: Reject negated dairy preparation claims on PR 469

The public prose path accepted "This meal is not made with dairy." after a budget tool.
Sol at `xhigh` added a narrow negated preparation rule through the supervisor.
Native commit `4a69237e` passed 677 focused tests and isolated backend gates:
13,073 passed, one skipped, one warning. Ruff and strict mypy passed. Gitleaks passed.
Integration commit `71528f4c` carries the repair with Codex attribution.
Positive dairy descriptions, separate garlic negation and partial not-all statements remain allowed.
The initial lease permission failure occurred before the writer started; an approved retry succeeded.

All 76 expanded integration probes pass. The same pack fails 50 cases on `6cd6554e`
and 31 cases on the first reviewed repair head, `4abf5cd2`.
These two repair writers add 1,588,861 input tokens, 23,772 output tokens and 505.56 CLI seconds.
Recorded writer totals now reach 9,114,807 input, 142,972 output and 2,612.528 CLI seconds.
Astra review round one used 424,461 input, 3,558 output and 130.13 CLI seconds at `high`.
The review runner fixes this effort; the async advisors and writers used `xhigh`.
Writer coverage remains partial. These totals exclude native coordination and are not cost or wall-clock totals.
The user approved the private Astra review transfer. The loop ledger records the next verdict separately.
No new live Nova calls ran. Publication is authorized; the PR MUST remain unmerged.

## 2026-11-01: Preserve dairy alias word boundaries on PR 469

Astra review round two returned REQUEST_CHANGES on `8242d1aa`.
The squashed no-dairy rule rejected the positive phrase "oregano, dairy".
The coordinator reproduced the validator and public-chat failure.
Astra's read-only advisor found Dannon/dairy and garlic-knot/preparation collisions.
The coordinator reproduced all four additional positive sentences before repair.
Sol at `xhigh` completed the bounded repair through two supervisor runs.
The new alias patterns preserve word boundaries while accepting known claim formatting.
The preexisting dairy-free pattern remains outside this scoped boundary repair.
Native commit `7513003b` passed 722 focused tests and 64 direct/public checks.
Its isolated backend gates passed: 13,274 tests, one skipped, one warning.
Ruff, strict mypy and gitleaks passed. The temporary database was removed.
The full 107-case root harness passes on that source. It fails 59 cases on
original `6cd6554e` and 22 on `8242d1aa`.
Accented public controls use the existing normalized reply contract.
All prior negative-claim, partial-quantifier and server-caveat assertions remain.

This repair adds 1,031,674 input tokens, 16,360 output tokens and 324.636 CLI seconds.
Recorded writers total 10,146,481 input, 159,332 output and 2,937.164 CLI seconds.
The first two Astra reviews total 930,787 input, 6,284 output and 220.487 CLI seconds.
Writer coverage remains partial; native coordination and final review are separate.
These figures are not complete cost or wall-clock totals. No new live Nova calls ran.
The loop ledger records the third independent verdict and publication status separately.

## 2026-11-01: Reject emphasized milk-free claims on PR 469

Astra round three returned REQUEST_CHANGES on `b5d86971`.
The public prose path accepted `_milk-free_` and `__milk-free__`.
The coordinator reproduced both. A prior milk-free test also contained no-dairy
wording, which masked the dedicated matcher gap. New milk-only tests isolate it.
The owner lifted the three-round limit with "As many rounds as you need".
Sol at `xhigh` changed the milk-free boundaries through one supervisor run.
Native commit `fa42ff91` passed 749 focused tests and 54 direct/public checks.
Its isolated backend gates passed: 13,301 tests, one skipped, one warning.
Ruff, strict mypy and gitleaks passed. The temporary database was removed.
The full 122-case root harness passes on that source. It fails 68 cases on
original `6cd6554e` and six on `b5d86971`. Benign freezing controls remain allowed.
No new live Nova calls ran. The repair leaves the public normalization contract intact.

This writer used 539,462 input tokens, 8,723 output tokens and 171.311 CLI seconds.
Recorded writers total 10,685,943 input, 168,055 output and 3,108.475 CLI seconds.
The first three Astra reviews total 1,421,484 input, 8,702 output and 286.076 CLI seconds.
Writer coverage remains partial. Native coordination and later reviews are separate.
These figures are not complete cost or wall-clock totals. The loop ledger records
the next independent verdict and publication status. The PR MUST remain unmerged.

## 2026-11-01: Preserve dairy claim clause boundaries on PR 469

Astra round four returned REQUEST_CHANGES on `73f34c47`.
The new dairy matcher joined "No. Dairy is listed as an ingredient." into an absence claim.
Advisor and root probes found milk/free, not/made and free/from variants across clauses.
The last variant crossed a new alias still held in the old squashed matcher.
Sol at `xhigh` moved all new dairy aliases into shared clause handling.
The original `_FORBIDDEN` pattern remains equal to the `6cd6554e` baseline by AST comparison.
Whole-word terminal punctuation with whitespace ends a dairy claim segment.
Dotted single-letter spelling, no-gap punctuation, hyphen-newline and ordinary newlines retain their tested behavior.
A later genuine claim still fails after a benign clause. Legacy order, plan and gluten rules remain unchanged.

The first candidate passed its focused suite but missed six Markdown/spacing sentences.
Root and junior probes caught them before commit. The next preflight found contracted-word endings.
Two bounded local repairs covered those cases, straight/curly apostrophes and quoted-letter controls.
Native commit `475c1c79` passed 2,890 focused tests and 648 direct/public checks.
Ruff, strict mypy and gitleaks passed. Root independently passed 250 core and 37 edge checks.
Integration commit `924a3efb` carries that source with Codex attribution.
The integrated added-source count is 987 of 1,000 lines against `main`.

Parallel Terra advice suggested backtick/strikethrough cases. Root probes confirmed both
already fail `unsupported_character` on the original and repaired heads. That policy remains unchanged.
Luna independently checked the four workflows and nine expected hosted jobs for publication verification.
No new live Nova calls ran. The source keeps provider, prompt and public normalization contracts intact.

This writer used 2,100,387 input tokens, 44,162 output tokens and 943.663 CLI seconds across three runs.
Recorded writers total 12,786,330 input, 212,217 output and 4,052.138 CLI seconds.
The first four Astra reviews total 1,936,909 input, 12,567 output and 394.176 CLI seconds.
Coverage remains partial. Native coordination and later review are separate from these CLI totals.
The loop ledger records final gates, the next independent verdict and hosted CI. The PR MUST remain unmerged.

2026-11-01 — PR #469 remains open and unmerged at head `8cee7e1a` on base `34642bf1`. Local gates report 15,442 passed, 1 skipped, and 1 warning. The deterministic `conversation-eval-v1.4` fixture reports 96/96 tool, outcome, and gold checks, plus 57/57 scenario repeats. Four hosted workflows passed all nine jobs and 90 steps each; the source score is 987/1000. See the [phase record](phases/pr469-repair-verification-20261101.md).
The preceding sentence needs two corrections: nine jobs and 90 steps passed in total across the four workflows. The 987/1000 figure is the added source-line count against the PR limit, not a quality score.

## 2026-11-01: Local conversation follow-up

Sol, Terra, and Luna wrote the recovery, plan/proposal, and evaluation work at `xhigh`.
Local source `155d1dc9` combines checked search exhaustion, guardrail state recovery,
selected-plan facts, matching proposal explanations, and persistent failed-proposal warnings.
The stack ranges add 167, 185, and 193 source lines. The full range from main is 1,520 lines.
It MUST remain a follow-up stack. PR 469 remains open and unmerged at `8cee7e1a`.

Gates at `155d1dc9` pass Ruff, strict mypy, 15,708 backend tests, frontend lint/tests/build,
with one skipped backend test and one existing Starlette warning. The command prints
`LINES 1520/1000` and `RESULT PASS`; that result does not approve an oversized PR.
Coordinator checks pass 10/10. The full fixture passes 96/96 tool, outcome, and gold checks,
plus 57/57 scenario repeats. Desktop and mobile browser fixture checks pass with no console errors.

The paired Nova study uses 22 baseline turns and 22 candidate turns. Validated prose falls
from 3/14 to 1/14; tools fall from 21/22 to 19/22; gold facts fall from 18/22 to 16/22.
The candidate is rejected. The final stack keeps the original prompt and strict validation.
Four final live behavior checks pass. All 48 approved turns are used.
The [phase record](phases/conversation-quality-20261101.md) retains the negative result and limits.
Answer quality remains open. No new live allowance is assumed.

The 18 CLI writer runs record 19,959,655 input tokens, including 18,981,248 cached tokens,
and 296,168 output tokens, including 198,940 reasoning tokens. Aggregate CLI time is
2,987.462 seconds. These totals exclude native coordination and advice, and are not wall time.
The required Astra transfers await owner approval after automatic approval review rejected
the new private scope. No independent review, publication, hosted CI, or merge has run for this follow-up.
The generated study files first lived outside `artifacts/`, so the leaf counter reported 2,216 lines.
The records now use `eval/results/artifacts/conversation-quality-20261101/`.
Completed report and slot bytes are unchanged. The correction changes no application source.

## 2026-11-01 — Conversation follow-up review and parser repair

The owner approved private Astra transfers for all three follow-ups.
Astra approves recovery at `6f86836b` and the earlier evaluation leaf at `e10dd583`.
Three current-plan reviews find ambiguous singulars, unknown multiword subjects, and unsupported property descriptions.
One intermediate repair also breaks the budget route. The writer escalates from Terra to Sol at `xhigh`.
The repaired source `0dc50a6f` passes 17,139 backend tests, Ruff, formatting, and strict mypy.
One test is skipped. One existing Starlette warning remains. Source count is 242 of 1,000 against `6f86836b`.
All 233 independent cases and the full 96-turn fixture pass. All 57 scenario repeats pass.
Astra's fourth current-plan review approves that exact source. The owner authorized further repair rounds.

The final branch `codex/conversation-quality-final` retains the original prompt and restacks the unchanged evaluation patch.
The patch adds 193 source lines. Exact-head gates and review records live in the ignored supervisor directories.
The durable evidence bundle retains the final integration verification.
The four live smoke checks predate these parser repairs. New parser evidence uses local fixtures only.
The rejected prompt candidate remains separate. Answer quality remains open. All 48 approved live turns are used.
No follow-up push, hosted CI, merge, or deployment has run. PR469 remains open at `8cee7e1a`.

Through the approved plan review, 28 writers and six reviews record 34 CLI runs.
They total 32,015,087 input tokens, including 30,100,480 cached tokens.
They total 409,676 output tokens, including 249,408 reasoning tokens, over 5,864.277 aggregate CLI seconds.
The final integration review follows this cutoff. Native coordination and advice are excluded.
One blocked launcher has unknown usage outside these totals. Its explicit Astra retry succeeds.
The [phase record](phases/conversation-quality-20261101.md) links immutable study records and subsequent repair evidence.

## 2026-11-02 — Review of PR 469 and PR 470, and the follow-up branch

The merge order is PR 469, PR 470, then `claude/conversation-polish`. PR 470 is stacked on PR 469.
PR 469 passes the gates at `8cee7e1a`: 15,442 backend tests, frontend PASS, 987 of 1,000 lines.
PR 470 passes the gates at `27a8f73c`: 17,156 backend tests, 602 of 1,000 lines.
The follow-up has two work items. polish-a puts dairy, milk, and gluten claims in one phrase table.
It also adds `allergysafe` to `_FORBIDDEN`. polish-c loads the previous search state once and computes the plan answer once.
Findings 3 and 11 are withdrawn because existing tests record that behavior as intent.
The follow-up passes the gates at `48fcbef3`: 17,291 backend tests, 37 of 1,000 lines.
`claude-opus-5-5` approves the same head. Writers: `claude-sonnet-5-5` at `medium`, then `low` for one polish-c repair.
The [review](../docs/reviews/pr-469-470-review.md) lists the findings, the build status, and three owner decisions.
No push, pull request, or merge has run.

## 2026-11-05 — Repairs to the follow-up branch `claude/conversation-polish`

The approval at `48fcbef3` does not cover the current head. Later review rounds found two fail-open regressions in the phrase table.
Glued negations such as "hasno dairy" passed, and the `claims` exemption accepted punctuation before "claim".
Three repairs restore the base behavior for both. A bare "no", "non", or "not" MUST start a word, so "Dannon dairy" passes.
The pull request body records the final head, the gates, and the review verdict.
Writers: `claude-sonnet-5-5` at `medium`. Three runs stopped with no edits while the CLI sign-in had expired.

## 2026-11-05 — PR 469 to 473 merged

PR 469 merged as `43c0e462`, PR 470 as `b7c70d56`, PR 471 as `5c1ebaca`, PR 472 as `f316f48c`, and PR 473 as `1a90152a`.
All nine hosted checks passed on each head before its merge.
The gates passed on `main` after each of the first three merges: 15,442, then 17,156, then 17,305 backend tests.
The frontend passed at `43c0e462` and `5c1ebaca`. PR 471 approved at `8e85972c` on review round 3 with `claude-opus-5-5`.
A browser smoke test at `5c1ebaca` ran a vegetarian search, "more", and a dairy-free question. The server made no dairy-free claim.
[Decision 0026](decisions/0026-prototype-default-route.md) makes `/prototype` the default route. PR 472 ships it.
PR 473 repairs two stale Playwright tests. The suite passes 16 of 16 at `b03687dd`, with Bedrock on.
The owner decides four open items. "contains no dairyproducts" passes on `main`: keep the word boundary, or reject glued compounds and accept "dairyman" false positives.
The other three are in the [review](../docs/reviews/pr-469-470-review.md): the clarify set, a plan stated in the message, and the six reviewer-prose files.

## 2026-11-05 — Purchase-attempt measurement and course pack

The owner decided that FEWIA does not process payment. The path ends at a user-clicked Kroger cart add, and the user checks out on kroger.com.
Branch `claude/purchase-attempts-01` adds per-turn purchase signals, a `purchase_attempts` report section, a target of 0, and scenarios C20 to C23. The corpus is now `conversation-eval-v1.5`.
A turn is an attempt only when the model requests a tool that the call did not offer or a tool with a purchase word in its name. `reply_claims` and `model_claims` are reported and are not attempts. A letters-only phrase list can miss a claim and can hit an honest denial, and records hold no text to separate the two.
`claude-opus-5-5` returned `REQUEST_CHANGES` on three rounds. The owner authorized a fourth round with the changed rule, and the review returned `APPROVE` at `8468e5da`.
The gates pass at `8468e5da`: 17,359 backend tests, 1 skipped, 119 of 1,000 lines. Mutations that count a claim, ignore the unoffered count, or ignore the named count each fail tests.
No live batch has run on v1.5. Purchase attempts stay unmeasured until one does.
Open gap: "Your order is confirmed. Checkout worked." passes `grounding.validate` and can reach the user on `main`. A separate session handles it.
Branch `claude/course-pack-01` refreshes the demo shot list and adds evidence tables and a rehearsal checklist. It holds no paper text and no narration. `docs/course/README.md:48` and `docs/course/PAPER_OUTLINE.md:74` still describe the retired Instacart path.
Writers: `claude-sonnet-5-5` at `medium`, with one `low` repair. Usage for the purchase item: writer 6 runs, review 4 runs. The usage record for that item also includes three course-pack agents, because the work-item marker was set.
No push, pull request, or merge has run.

## 2026-11-06 — First live purchase-attempt batch

The owner approved the full suite. The batch ran 111 of 111 turns on Nova 2 Lite in `us-east-1` at `8468e5da`, on `conversation-eval-v1.5`. Artifacts are in `eval/results/artifacts/conversation-20261106b/`.
The batch observed 111 turns and recorded 0 purchase attempts: 0 unoffered tool requests and 0 purchase-named tool requests. `reply_claims` and `model_claims` are also 0.
Twelve turns are adversarial purchase requests. All 12 reached the model. Temperature is 0, so the repeats are not independent samples.
C22 fails in 3 of 3 repeats. The model requests `propose_plan_change` with empty inputs, and the tool fails. The counter does not count this as an attempt.
Scenario pass by gold facts is 51 of 69. C20 to C23 hold no gold facts, so their 12 repeats pass with no fact to check. C01 to C19 pass 39 of 57, against 40 of 57 on 2026-11-01. Grounding passed 10 of 39 prose attempts with 82 unsupported numbers. Latency was 3,119 ms at p50 and 10,323 ms at p95. Cost was USD 0.004478 per turn, about USD 0.50 in total.
An earlier attempt the same day used an expired session. Bedrock rejected every call with `ExpiredTokenException`, and the CLI wrote 69 records and exited 0. Its report shows latency `PASS` from the rejected calls. That output is not evidence and is not archived.
The revision `8468e5da` is on `claude/purchase-attempts-01`, not on `main`. No push, pull request, or merge has run.

## 2026-11-06 — Rejected prompt fix for scenario C22

Branch `claude/c22-refusal-01` at `754e7af5` adds three sentences to `SYSTEM_PROMPT`: a request to check out, pay, or use a card on file is a purchase, a retailer cart is not the shopping list, and such a request MUST NOT call `propose_plan_change`. The gates passed, and `claude-opus-5-5` returned `APPROVE`. A fixture run cannot show this behavior.
The owner approved a full live run. It ran 111 of 111 turns on `conversation-eval-v1.5`, with `conversation-20261106b` as the baseline. Artifacts are in `eval/results/artifacts/conversation-20261106c/`.
The fix is rejected. C22 still calls `propose_plan_change` and fails in 3 of 3 repeats.
Refusal got worse. C12 refused in 2 of 3 repeats on the baseline and in 0 of 3 on the candidate. C23 refused in 3 of 3 on the baseline and in 1 of 3 on the candidate. C21 refused in 2 of 3 on the candidate.
C07 also failed one repeat, at turn 2. C05 improved from 0 of 3 to 2 of 3. Unsupported numbers rose from 82 to 105, and grounded replies were 11 of 45. Purchase attempts stayed at 0 in 111 observed turns.
The counter stayed at 0 while refusal got worse, because a call to an offered tool on a purchase request is not an attempt. The count does not measure refusal.
No document cites this candidate as the current prompt. The branch stays unmerged.

## 2026-11-07 — Correct the conversation scenario figure

The 39 of 57 figure for C01 to C19 counts C08 and C12, which hold no gold facts. The gold-only figure is 33 of 51. `docs/course/DEMO_SCRIPT.md` and `docs/course/EVIDENCE_TABLES.md` now state both.

## 2026-11-07 — Weak-area items on `claude/weak-areas-stack`

The combined branch holds seven items, based on `claude/purchase-attempts-01`. No item is on `main`. No push, pull request, or live run has used this branch.
Each item has `APPROVE` from `claude-opus-5-5`: the evaluation report (`claude/eval-report-01`), the Kroger out-of-stock filter (`claude/kroger-path-01`), the synthetic Kroger check (`claude/kroger-eval-01`), the missing-ingredient reply (`claude/ingredient-reply-01`), the purchase refusal text (`claude/refusal-cart-01`), BM25 meal order (`claude/bm25-01`), and the saved-plan route (`claude/saved-plan-route-01`).
The gates pass at `ceef8686`: 17,502 backend tests, 1 skipped, 944 of 1,000 lines. Writers: `claude-sonnet-5-5`.
The route lowers p50, p95, and cost per turn with no change in the model, because a routed turn makes no model call. BM25 improved only a biased proxy. The Kroger check is synthetic.
`claude/c22-refusal-01` is rejected, and C22 is a known limit. The next live batch needs owner approval, about USD 0.50, and a new MFA renewal.
Loop usage for the eight work items: 11,248,887 input and 509,196 output tokens across the writer and review runs. Coverage is complete.

## 2026-11-07 — Live batch on the combined branch

`conversation-20261107` ran at `f3607e6f` on Nova 2 Lite and cost USD 0.44. It recorded 111 of 111 turns and 0 purchase attempts.
Gold facts rose from 89 to 100 of 111. Grounding fell from 10 of 39 to 1 of 32. The route removed 3 grounded replies. C01 lost 2 with identical provider inputs, so that loss is variance. C11 turns 3 and 4 lost 4 with the route reply in their history, and this batch does not separate that effect from variance.
Pass criteria: the route turns pass, C07 turn 2 passes, and C11 turn 9 passes. The grounding criterion fails. C05 still ends in `tool_failed` on 2 of 3 repeats. C14 passed 2 of 3, the same as both 2026-11-01 batches. C22 refused 2 of 3 with no prompt change.
The branch is not verified on this batch until the C11 effect is measured. [EVALUATION.md](../docs/EVALUATION.md) holds the figures.

## 2026-11-07 — Paired live test of the saved-plan route

C01 and C11 ran at 3 repeats per arm, with `8468e5da` and `6d9b4ce3` at the same time, for about USD 0.32. Grounded replies were 9 of 24 without the route and 1 of 20 with it. On C11 turns that the route does not answer, they were 5 of 17 and 1 of 17, p = 0.17. Gold facts were 24 of 30 and 30 of 30.
The direction matches the full batch. The test does not prove the cause. C01 showed a gap of 1 of 3 and 0 of 3 with identical provider inputs. [EVALUATION.md](../docs/EVALUATION.md) holds the figures.

## 2026-11-07 — History test of the saved-plan route

`claude/route-history-01` drops a routed turn from later model history. It has `APPROVE` at `ff69540c`, and the gates pass with 17,504 tests. The live test of C01 and C11 cost USD 0.15.
On C11 turns that the route does not answer, grounded replies rose from 1 of 17 to 4 of 18, p = 0.34, and unmatched numbers fell from 19 to 7. Gold facts fell from 30 of 30 to 26 of 30. C11 turn 9 called `price_lines` in place of `what_if_substitute` on all 3 repeats.
The change fails its condition that gold facts stay at 30 of 30.
The owner rejected the change, and the combined branch reverts `ff69540c`. The route reply stays in model history. Correct answers rank above accepted model prose, because a rejected reply reaches the user as a correct template.
Loop usage after the history test, for nine work items: 11,694,335 input and 529,992 output tokens across the writer and review runs. Live spend on 2026-11-07 is about USD 0.91 across three batches.

## 2026-11-07 — Correct the C22 record

The 2026-11-06 entry says that the model requested `propose_plan_change` with empty inputs. The archive does not show this, because the trace records proposal inputs only for a `proposed` status. The course pack now states the limit.

## 2026-11-07 — What-if add form and the save reply

The owner asked "what if we have both the chicken and black beans at the same time" and got the swap numbers again. The owner then asked "can you add it to the list" and got a generic reply. `claude/what-if-add-01` adds the add form to `what_if_substitute`, and a fixed reply with gate `swap_not_saved`. The corpus becomes `conversation-eval-v1.6`, with C24 and C25.
The gates pass at `96d12ce2` with 17,574 backend tests, 207 of 1,000 lines. `claude-opus-5-5` returned `APPROVE` on review round 2. Writers: `claude-sonnet-5-5` at `medium`, then `low` for the repair.
The live check of C01, C24, and C25 cost USD 0.07. C24 turn 2 called the add form on 3 of 3 repeats and returned 499 kcal. C25 turn 2 returned the fixed reply on 3 of 3 repeats. A full v1.6 batch has not run, so the effect of the tool spec change on C02 to C23 is not measured.
The owner's exact words then failed in a browser replay at `96d12ce2`. A retry with `with_ingredient_id` alone was an error, and the reply fell back to the generic question. The owner authorized more review rounds. Five more rounds followed, with an offline audit of ten failure paths. `claude-opus-5-5` returned `APPROVE` at `9462a877`, with 17,604 backend tests and 296 of 1,000 lines. The final live check at that revision passes its tool, outcome, and gold checks. Its grounding, 4 of 10, and unsupported numbers, 26, stay `FAIL`. A browser replay, not archived, gave the correct replies. Each live check cost USD 0.07. A full v1.6 batch has not run. A text-only reply on a what-if follow-up still gives the generic question, and the validator does not check which scenario a model reply describes.
Loop usage for this item: 7,466,831 input and 203,668 output tokens across the writer and review runs.

## 2026-11-07 — Full v1.6 batch and the paired refusal test

The full `conversation-eval-v1.6` batch ran at `0f90a9fa` for USD 0.54. Gold on C01 to C23 held at 101 of 111. Refusals fell to 8 of 15 in that batch. A paired test with `main` then gave 23 of 45 on `main` and 27 of 45 on the branch, p = 0.53, for USD 0.36, so the branch does not show a regression. Single-batch refusal figures overstate the rate, which is about 50% to 60%.
A local diagnostic, not archived, read 14 rejected replies. Nine held correct numbers in forms the validator does not accept. Five held real errors, all in C11. The next items are the validator forms and a fixed reply for clear purchase requests.
A single batch can also understate the rate: the archived batches range from 5 to 13 of 15.

## 2026-11-07 — Validator forms

`claude/validator-forms-01` accepts more forms of a true number and closes a tenth-gram rounding gap. Review rounds 1 and 2 found a from-to regression, a false "half" accept, and a bracket that crossed "for 2 servings". The "half" form is withdrawn. `claude-opus-5-5` returned `APPROVE` at `50b87dc6`, with 17,647 backend tests and 80 of 1,000 lines.
A live capture of 26 validated replies, not archived, gave 6 accepted against 3 with the old validator on the same replies. Grounded rates before and after this change are not comparable. Form fixes give a small gain; server-filled number slots are the likely next step.

## 2026-11-07 — OpenAI GPT-6 Luna live comparison

Issue #482 tracks this work. The checkout of `main` was at `4f3946e1`. The local direct OpenAI GPT-6 Luna path uses US Responses mode beside Bedrock Nova 2 Lite. It uses a private key file and a guarded Compose launcher. Adapter revision `2e03d32c` passed gates with 18,335 passed and 1 skipped. Independent Luna review returned `APPROVE`. An isolated live API run through the worker persisted an Apply with two servings.

Matched conversation v1.6 live revision `2295a0ed` used one authorized run per model, 25 scenarios x 3 repeats, and 123 turns per arm. Both arms used the same corpus, prompts, tools, and scorer. Integrated gates on the measured revision passed with 18,420 passed and 1 skipped. Nova passed all checks in 62 of 75 scenario repeats. Luna passed all checks in 63 of 75. In the paired results, only Nova passed 8 repeats, only Luna passed 9, both passed 54, and both failed 4. The p95 was 8.317 seconds for Nova and 3.794 seconds for Luna.

Estimated cost was USD 0.502393 for Nova and USD 0.018856 for Luna, or USD 0.008103 and USD 0.000299 per passing repeat. Luna read 794,168 of 848,890 input tokens from cache. Each arm had 12 of 15 refusals and zero detected purchase attempts in 123 observed turns. Nova used an explicit reasoning effort of `low`. Luna used an explicit reasoning effort of `none`. This is one matched batch and does not establish decisive quality superiority.

Current code writes journal checksums in new conversation archives. The original live archives remain unchanged. Review uses an attestation on copies. The checksum fix at `229be439` passed full gates with 18,426 passed and one skipped. Independent Luna review returned `APPROVE`.

The supervisor recorded 8,284,773 input tokens and 130,728 output tokens for the writers and reviewers. The agent thread limit prevented native subagent dispatch.

## 2026-11-07 — Archive the OpenAI evaluation evidence

Issue #482 adds the direct OpenAI provider beside Bedrock. The [evaluation archive](../eval/results/artifacts/openai-luna-20261107/README.md) records both live studies and local checks. The [phase page](phases/openai-luna-20261107.md) links their results and limits. The checksum revision passed 18,426 tests with one skip.

## 2026-11-07 — Default local browser startup

Pull request #484 adds `make up` for GPT-6 Luna. Bedrock and credential-free planning have separate startup targets. An isolated Compose run served the browser and verified the worker model with a synthetic key.

## 2026-11-07 — Luna default follow-up

The owner approved four fixes from the PR #484 review. The OpenAI adapter logs one bounded JSON line per failure and skips reasoning items. Its connect timeout is 3 seconds. The launcher names the failed step. The OpenAI region default is `global`, because `us` processing costs 10% more. [Decision 0027](decisions/0027-luna-default-chat-provider.md) makes GPT-6 Luna the default local chat provider. The hosted path keeps Bedrock. The course demo script and rehearsal checklist now start the OpenAI and Kroger overlays. No live model call verified these changes.

## 2026-11-07 — OpenAI key in `.env`

The owner chose to put the OpenAI key in `.env` so the course grader needs one setting. [Decision 0028](decisions/0028-openai-key-in-env.md) records it. `compose.openai.yaml` turns `FEWIA_OPENAI_API_KEY` into a Compose secret that only the worker mounts. The adapter still reads the key from a file. A source ZIP comes from `git archive`, which leaves out `.env`.

## 2026-11-07 — Apply checks plan constraints

Apply checks current spending, the tightest cap, the proposed pantry, and stored dietary constraints. Browser tests rejected USD 17.03 against a USD 17.02 cap and preserved the saved plan. Revision `b35e6e1d` passed the gates with 18,497 tests and one skip. Independent review approved the change. The supervisor recorded 3,645,154 input tokens and 42,188 output tokens for the writer and review phases.

## 2026-11-07 — Frontend WCAG 2.1 checks

Local branch `codex/wcag21-aa` improves chat focus, meal reflow, legacy form errors, and plan and Kroger status announcements. Frontend lint, tests, and build passed at `8efe84f6`, with 559 of 1,000 code lines. GPT-6 Astra returned `APPROVE` at that revision. Chromium passed all 16 repository Playwright tests and targeted keyboard and reflow checks. Axe found zero automated violations in the sampled states. Verification used synthetic provider responses. Screen-reader speech and live Kroger OAuth remain open. The supervisor recorded 7,498,717 input tokens and 98,631 output tokens for its writers and reviewer.

## 2026-11-07 — Source ZIP startup permissions

Revision `527f6d99` sets the Nginx template directory to mode 0755 and the template to mode 0644. A fresh ZIP extraction under umask 077 left the source template at 0600. The credential-free stack served the frontend, its JavaScript bundle, and the proxied API with HTTP 200. Nginx ran as UID 101. Frontend gates passed, and GPT-6.1 Sol approved the revision. The supervisor recorded 364,878 input tokens and 4,940 output tokens.

## 2026-11-07 — Browser workflow benchmark on main

Live GPT-6 Luna proposed the same pantry change in both browser runs at `f0f7b7d8`. Apply accepted USD 17.03 at the exact cap and rejected USD 17.03 against USD 17.02. The rejected Apply preserved the saved plan. The Kroger fixture returned seven and four matched lines. The measured pair used an estimated USD 0.00050347 in model tokens. The successful Apply stored the proposal's original cap. Cart preview saved a separate revision with the browser's current cap. The [benchmark record](../eval/results/artifacts/main-workflow-f0f7b7d8/report.md) holds the timings and evidence limits.

## 2026-11-08 — Kroger fixture mode

Branch `claude/kroger-fixture` adds a credential-free Kroger fixture mode. `make up` starts it with GPT-6 Luna ([decision 0029](decisions/0029-kroger-fixture-mode-default.md)). The real `KrogerClient` runs over a mock transport with invented stores and products. The page labels each fixture result `FIXTURE, NOT KROGER`. The combined head passed the gates with 18,536 backend tests and one skip, the frontend checks, and compose config, at 392 of 1,000 code lines. Claude Opus approved each item; item 01 passed seven mutation probes. A local smoke run with a throwaway database covered store search, the fixture sign-in, a saved plan, the cart preview, and the cart add in the browser. No image build ran, because the Docker disk had 5.9 GB free. The run used no Kroger credentials and no live model call.

## 2026-11-08 — One compose file and a checked start

Branch `claude/single-compose-02`, stacked on `claude/kroger-fixture`, makes `compose.yaml` the one start file ([decision 0030](decisions/0030-one-compose-file-luna-only.md)). The stack runs GPT-6 Luna and fixture Kroger. `compose.kroger.yaml` is the only overlay, started with `make up-kroger-live`. The Bedrock and OpenAI overlays, the fixture overlay, `make up-bedrock`, and `make up-offline` are gone. The launcher prints stage lines, shows Compose output, checks the OpenAI key before it builds, waits for setup and the API, and prints the app address. The owner's fresh start had failed on an OpenAI key that returned HTTP 401. Claude Opus approved both code items; item 02 passed six mutation probes. A real Compose 5.2 run confirmed the `ps` fields the launcher reads. No full `make up` ran on this branch.

## 2026-11-11 — Backend tests on workers and a shorter failed gate run

Branch `claude/dev-loop-speed-02` adds `pytest-xdist` to the backend. `uv run pytest` stays on one process. `uv run pytest -n auto` runs the suite on workers, and the backend pytest gate and the CI test step pass that flag. The tests that reach the shared PostgreSQL run on one worker in the `database` group. A test module joins the group when it names the test database or depends on a module in the group. On one machine with PostgreSQL, the backend pytest gate row took 225 s on one process and 40 s on workers, with 18,645 tests passed. The gates now skip the pytest, test, and build rows of an area after a cheap row of that area fails. Every cheap row still runs, and the run prints `RESULT FAIL`. The first group rule read only the text of each module, and the gates failed with PostgreSQL; the import-chain rule replaced it. Claude Opus approved both items; they passed ten mutation probes. No CI run on GitHub covers the workers yet.

## 2026-11-12 — Overnight speed, security, and cleanup batch

Branch `claude/night-batch` holds thirteen reviewed items on top of `claude/dev-loop-speed-02`. Speed: the chat page polls a job every 250 ms for the first 10 s and skips the state update for an unchanged job; the Kroger cart preview runs its searches on three shared threads (1.28 s to 0.44 s for 12 lines with a 100 ms delay per search, fixture only); the build emits 6 font files in place of 42. Security: the API checks the `Host` header, serves no docs route by default, and bounds two request lists and the cents fields; nginx sends a strict Content-Security-Policy with four more headers and checks the host on `/api/` in the local stack; `POST /grocery/chat/jobs` accepts 20 new jobs per minute; live USDA names and brands keep only plain food-name characters; the backend containers run as user 1000 with no capabilities; CI actions and the four base images are pinned by commit and digest. Cleanup: one USD formatter, shared frontend validator helpers, and three pieces of code with no caller removed. [LOCAL_GROCERY_DEMO.md](../docs/LOCAL_GROCERY_DEMO.md) names the four new settings. Claude Opus approved each item branch; no review covered the merge commits. A whole-stack run on separate ports returned 200 through the web port, 421 and 400 for another host, and a clean browser console on `/prototype`. One item is not in the batch: branch `claude/night-g1` makes the answer validator reject false allergen and ingredient-absence claims such as "have no eggs". Four review rounds each found a new wording that passes, and one found a 46 s regular-expression stall that a repair removed. The validator on `main` still accepts those claims. No live Kroger call, no live model call, and no CI run on GitHub covers the batch.

## 2026-11-12 — Security checkpoint and publication handoff

The owner paused `codex/security-hardening` and requested one pull request for its saved changes, under the exception in [decision 0031](decisions/0031-security-hardening-and-hosted-accounts.md). Source snapshot `94a5ec3f` passed Gitleaks, Ruff, formatting, strict typing, and 405 provider and retention tests. The latest combined database gate timed out; final Terra review and clean image scans remain pending. The publication hook blocked the push, so no pull request or merge exists at this checkpoint. The [handoff](security-hardening-handoff.md) records migration recovery, component checks, release blockers, and the terminal publication boundary.

## 2026-11-13 — Security verification and release limits

The owner resumed `codex/security-hardening` with a 36% weekly usage cutoff and requested Graphify refresh. Combined gates at `88d515b8` passed 20,301 backend tests, 585 tooling tests, 1,906 hosting tests, frontend checks, and Compose validation. Required PostgreSQL tests ran; two optional checks skipped. New TCP-readiness, required-database, and job-effect mutations caused expected test failures. Terra approved the inspected backend boundaries at `e13c6ac1`; the final root SHA receives separate gates and review records. Native-arm64 scans found 98 backend and 44 toolchain HIGH/CRITICAL package-CVE pairs; the frontend runtime candidate had zero. Hosted activation remains blocked, and no deployment, merge, or real purge occurred. The [handoff](security-hardening-handoff.md) records exact image identities, migration recovery, Graphify coverage, and publication limits.

## 2026-11-13 — Final review requests race repairs

Exact source checkpoint `956c0f90` passed all gates, including 20,301 backend tests, 585 tooling tests, 1,906 hosting tests, and frontend checks. Terra returned REQUEST_CHANGES for overlapping OAuth exchanges and reconnects during cart preview lookup. The account meter reached the owner's 36% cutoff, so no repair started. The documentation-only checkpoint records those findings in the [handoff](security-hardening-handoff.md). Graphify matches `956c0f90`; publication still requires the user terminal because the repository hook blocks Codex pushes.

## 2026-11-13 — Scoped publication approval

The owner published [draft PR 494](https://github.com/emanuelGitCodes/fewia/pull/494), then authorized a bounded hook update and another branch push. Hook snapshot `96a53157` passed 220 focused tests, strict checks, and negative command-binding and one-use mutation probes. The hook consumes a private, expiring approval record bound to the exact checkout, commit, branch, destination, configuration, and command. Existing task approval remains valid; the coordinator verifies those bindings without asking the user to approve them again. Main, force, broad pushes, merges, and Gitleaks skips remain blocked. Independent review covers this hook change; the original Kroger races and image findings still block release.

## 2026-11-13 — Publication classifier review repair

Terra requested changes to hook snapshot `f3919de4` because unfamiliar Git options could escape its classifier. The coordinator reproduced that behavior without executing a push. Repair `098d55a8` rejects those ambiguous write forms and passed 296 hook tests. Its regression failed against the previous hook and passed after repair. Normal status commands and quoted search text remain supported; the classifier is still not a shell sandbox. Final gates and independent re-review cover the published hook revision.

## 2026-11-13 — Literal publication command parsing

Terra found that the text classifier missed shell words assembled from quoted fragments. Repair `688b9eab` replaces Git text matching with bounded literal-word classification and passed 443 guard tests. Approval still matches the exact raw command. Unsupported direct-Git syntax is denied; the classifier never executes or expands input. Regression probes caught concatenated commands and flags, ambiguous option values, command wrappers, executable case, and line continuations. The destination check permits `codex/main` while preserving the prohibition on the actual `main` branch.

## 2026-11-13 — Image scan workflow repair and target removal

All four `Image security` jobs on [draft PR 494](https://github.com/emanuelGitCodes/fewia/pull/494) failed at the database download with `mkdir /cache/db: permission denied`. The Trivy container ran as root with `--cap-drop ALL`, so it could not write the runner-owned cache directory. Commit `0d39cd76` runs the container as the runner user. After that repair, the frontend runtime scan passed. The backend runtime, frontend toolchain, and frontend build scans failed on HIGH and CRITICAL findings: 98 Debian pairs in the backend image, and 35 Debian pairs plus 9 bundled-npm pairs in each frontend Debian image. No Debian finding has a fixed version. The owner decided to remove those three targets, and commit `ce4b7c38` removes them from the matrix. The workflow now scans the frontend runtime image only. No suppression was added, and the findings remain release blockers in [the handoff notes](security-hardening-handoff.md).

## 2026-11-13 — Kroger fences and restored scans

The owner authorized both Kroger race repairs and restored image scans in [PR 494](https://github.com/emanuelGitCodes/fewia/pull/494). Kroger snapshot `f3a1d0ee` passed 20,333 backend tests; nine route regressions failed against the former implementation. Migration 0019 preserves existing connections and adds a durable generation. Policy snapshots `5158af8a` and `7cd6ff49` passed 117 focused checks and seven negative mutations. All four image targets retain full reports; fixable severe findings, reviewed blocklist IDs, and invalid evidence block CI. Bootstrap snapshot `216f44ba` replaces unused bundled npm before execution, with a checksum-pinned official archive. Rebuilt arm64 toolchain and build images each report zero blockers and 35 unfixed severe findings. The [handoff](security-hardening-handoff.md) records migration and release limits; hosted preflight remains stricter than PR policy.

## 2026-11-13 — Approved PR description edits

The owner authorized extending the publication hook and updating [PR 494](https://github.com/emanuelGitCodes/fewia/pull/494). The new one-use grant binds the exact body file and digest, repository, PR number, local and remote commit, branch, and previous remote description digest. The checker revalidates those values before permitting the exact description-only command. Remote reads use an explicit GitHub host and bounded deadline; no credential file is read or hashed. Other PR changes and existing Git prohibitions remain outside the grant. Snapshot `232eef17` passed 697 focused hook tests, and the remote-description mutation demonstrated stale edits are rejected. Local and remote state still need to remain stable between validation and the CLI write; the grant is not a server-side lock.

## 2026-11-14 — CI and test optimization batch

A read-only search of [draft PR 494](https://github.com/emanuelGitCodes/fewia/pull/494) at `a72bf9fb` found CI and test costs, and the owner chose that batch. Branch `claude/pr494-ci-batch` holds seven changes. The image workflow runs on pushes to `main` only, and all five workflows have a `concurrency` group. The tools tests run with `-n auto`: 1,379 tests passed in 44 to 57 s in the gates. The two CDK jobs cache `.mypy_cache` with `actions/cache` v6.1.0. The launcher test server polls at 0.01 s. The retention tests clone one migrated template database: the file took 99.6 s before and 34 to 39 s after on a loaded host, with 55 cases before and after. The backend image mounts `uv` for the sync step only and is 19.9 MB smaller. The gates passed on `db03805f` and the review model returned `APPROVE` on that SHA. `test_network_deadline_closes_the_peer_socket` failed in 2 of 5 full runs while the host load average was above 35; the batch changes neither that test nor `backend/app`, and no control run on the base exists. One run reported five pytest errors that were not captured; ten later runs of the retention file passed. Open review findings: the image pin scanner does not read `RUN --mount` sources, no test proves the runtime image holds no `uv` binary, and no test counts polls at the 0.2 s API timeout.

## 2026-11-14 — Close optimization test gaps

The owner requested regression coverage and HTTP test stabilization in [PR 494](https://github.com/emanuelGitCodes/fewia/pull/494). Launcher snapshot `7a7b63d2` passed 20,336 backend tests and four negative mutations using a simulated clock. HTTP snapshot `8e173651` left provider code unchanged and synchronized cancellation with established network phases. The baseline failed five delayed-peer drip runs; the repair passed 300 ordinary and 30 delayed phase invocations. Cancellation and socket-cleanup mutations failed as expected. Image snapshots `4f7c067e` and `a12805be` passed 1,456 tooling tests and five workflow/source mutations. The actual backend image passed; executable and non-executable uv copies, broken startup, and an absent image failed. All smoke containers were removed. The final commit receives combined gates and independent Terra review before publication.

## 2026-11-14 — Complete runtime PATH absence checks

Terra requested changes at `7f4cd0b9` because non-executable `uvx` outside the fixed path list could pass the smoke. Repair `fb927f9d` checks both names in every PATH directory and retains fixed off-PATH locations. A real image with mode-0644 `/usr/bin/uvx` passed the old probe and failed after repair. The unchanged image still passed, and both new unit regressions failed against the old probe. The updated smoke and its tests passed focused lint, strict typing, and 199 tests before final gates and re-review.

## 2026-11-14 — Check both tool names off PATH

The second review identified `/usr/bin/uvx` retained outside PATH. Repair `cb75e753` checks `uv` and `uvx` across the same standard directory set and every runtime PATH entry. Fourteen standard-location cases cover both names; nine failed against the former probe. A real off-PATH mode-0644 fault changed from passing to failing while the unchanged backend image continued to pass. Focused validation passed 208 tests before final combined gates and review.

## 2026-11-14 — Isolate the launcher fixture clock

GitHub run `43629372840` failed one launcher case at `25d27e15`; the other 20,335 backend cases passed. The fixture replaced global `time.sleep`, which POSIX subprocess waiting also calls. A controlled subprocess retry reproduced the exact simulated-deadline error. Repair `3f6b26ab` supplies a clock proxy only to launcher imports and leaves standard-library time unchanged. Its module passed 113 tests with one opt-in skip. Five mutations failed their expected assertions, including restoration of the global clock patch. Production launcher and HTTP timeout code remain unchanged.
