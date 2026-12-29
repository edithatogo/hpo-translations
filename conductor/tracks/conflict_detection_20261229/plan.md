# Read-only conflict detection plan

Status: in progress. PR #40 remains unreceived. Its original feature-branch
push is witnessed. Native Windows workflow-validator compatibility is now
witnessed; a subsequent test-style lint failure and fresh full receiving
checks remain open.

## Phase 0: Dependency, Blocker, Source, and Automation Gates

- [x] Read the external-action policy, Conductor workflow/template, product
  guidelines, current QC/Docs/privacy callers and repository state.
- [x] Declare dependencies on the existing Pixi foundation and Conductor
  validation tracks, plus the externally received controller at
  `47d11100b2be3174c9f00d2031e532e3171eb304`. No model qualification is needed
  for this read-only caller. The F03/F06/F07 record in Repository Standards
  remains authoritative for the wider initiative.
- [x] Record source access as public repository metadata and pinned trusted
  automation. No ontology, translation, restricted or private payload is used.
  The restricted payload policy commits only the caller and these Conductor
  records; credentials and original execution archives stay outside source.
- [x] Run a fail-fast probe of the reused renderer: the intended immutable
  caller parses with read-only events and permissions; a mutable revision and
  an observer-completion subscription are both refused by existing guards.
- [x] Define the artifact contract: committed caller/specification/plan/index/
  metadata and dependency links; local source/tree/review receipts; subsequent
  original Actions artifacts and explicit refusal results. All are assessment
  evidence; none is a translation promotion or source-ingestion approval.
- [x] Assign one implementation owner for these seven paths and an independent
  review agent. Other agents may inspect evidence in parallel without edits.
  The coordinating repository owner retains merge ownership.
- [x] Declare branch `feature/conflict-detection-20261229`, PR target `main`,
  one bounded enrollment commit, existing GitHub Actions gates and a fresh
  head/base observation before receiving. The owner's current estate rollout
  authorization covers ordinary PR work on this owner repository; existing
  pre-push controls and exact-action approval requirements are preserved.
- [x] Start telemetry: in-session implementation and independent review,
  native Python validation, no inference or model selection. Record actual
  commands, source hashes, refusal reasons and unobserved events in receipts.

Known blocker: the local Linux preparation environment cannot run the locked
Windows-only Pixi task environment. This blocks a local claim for `pixi run qc`,
`pixi run lint`, `pixi run test-all` or `pixi run vale-check`; it does not turn
their configured hosted checks into optional gates. The implementation owner
retains focused native configuration/Conductor evidence. The merge owner must
inspect actual `QC`, `Docs` and `Privacy and secrets` results on the candidate.

Expected blockers include unavailable hosted runners, stale source, Actions
policy refusal and missing original artifacts. Keep the candidate unreceived
when any required check is unavailable. Do not relax policy, install an
alternative writer or count an unexecuted caller as coverage.

## Phase 1: Bounded caller and lifecycle records

- [x] Prepare the standard-runtime caller from the existing renderer with
  all-branch push, exact upstream names, daily and manual routes.
- [x] Preserve the existing application workflows and all unrelated tree entries.
- [x] Validate the new metadata and plan with the existing Conductor functions,
  all actual track metadata for dependency references, native Git identities
  and the complete focused diff.

The unchanged Conductor validator passed new metadata, plan, lifecycle and
candidate-path checks and the dependency graph using all 24 existing track
metadata records plus this track: zero errors. This is focused native validation,
not the full Windows Pixi or repository payload scan. The renderer probe also
passed its intended configuration and both expected refusal cases. Exact
source, tree, command and report identities remain in the local evidence packet.

- [x] Commit the reviewed ready unit with the track identifier through the
  authorised coordinating lane. Retain candidate bytes and exact parent/tree.

## Phase 2: Independent review and hosted receiving

- [ ] Run independent implementation, reliability and authority review against
  the bounded diff, specification, metadata, dependency graph and artifact
  contract. Resolve substantive findings and repeat affected validation.
- [x] Open the ordinary PR with exact validation, review, source identity,
  payload policy and incomplete-gate evidence. Record PR and checks URLs.
- [ ] Verify the actual existing QC translation checks, tests, Conductor checks,
  provenance/governance checks and lint; Docs validation; and privacy checks.
  Existing documentation deployment remains governed by its original condition.
- [ ] Reobserve the head and target base, receive through the ordinary PR,
  and verify the resulting default tree before recording merge completion.

## Phase 3: Operational observation and track completion

- [ ] Verify active default-branch registration and original post-merge push
  and CI-completion run/job/artifact bindings.
- [ ] Record counts, latency, unavailable scope and negative results. This
  repository-scoped caller uses its existing ephemeral attempt state; it does
  not establish durable estate queue fairness or private-estate coverage.
- [ ] Complete track-scope independent review, record merge reachability and
  hand off scoped event evidence. Keep broader event/service qualification open.

## Validation commands and rollback

Use `pixi run qc`, `pixi run validate-conductor`, `pixi run test-all`,
`pixi run lint`, `pixi run vale-check` and the existing workflow's remaining
governance/drift checks in their declared Windows environment. During bounded
local preparation, run the unmodified Conductor metadata/plan/dependency
validators and renderer contract against the exact source; label that result
as focused validation. `git diff --check` must pass for the actual candidate.

If existing policy prevents receiving or execution, retain the original
diagnostic and hold. An ordinary reviewed revert can remove this bounded
caller after receiving; no repository setting or source-governance decision
is changed as a workaround.

## Native workflow-validator compatibility

The initial seven-path source was independently reviewed and published in
[PR #40](https://github.com/edithatogo/hpo-translations/pull/40), head
`ff98984d691d33e1c70db106b4843c566772465d`, tree
`ce88b123290a03b7c229a9675fa03d36d4ec7b9b`. The actual Windows QC run
[52554006157](https://github.com/edithatogo/hpo-translations/actions/runs/52554006157)
tested merge `fdfc3c88fb9b3db257e2a55c9155453baeb704d5` with that same tree.
Translation QC, Conductor validation, all 297 tests, and every subsequent
ontology/governance/drift check passed. The final lint step failed because
the locked rhysd/actionlint 1.7.12 parser rejects the caller's documented
job-level `cache-mode: none` field. The original log SHA-256 is
`0d082ce50a471855ea22dc2e42f2ea487d182335ff0c782fd8389a276f8617d3`;
independent negative receipt SHA-256 is
`ed4d84d789fd8bd1111ade399b1c02873d74732a0628974b951a8918e0d23e52`.
Neither the successful tests nor the successful observer make this QC run
successful.

GitHub documents this cache restriction in its
[workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idcache-mode).
The original parser's [support PR #745](https://github.com/rhysd/actionlint/pull/745)
was still open at inspection. Repository Standards already receives and runs
the supported kjanat/actionlint 1.17.1 native component in its source-quality
workflow. This bounded follow-through reuses that release for the existing
Windows-only Pixi `actionlint-check` task. The task obtains the fixed Windows
amd64 asset, verifies its SHA-256 before extracting only `actionlint.exe`,
prints native executable identity, and invokes the same no-argument lint.
Archive, executable, download and process budgets are bounded; a mismatch,
missing binary, setup failure or native lint failure is a failed task.

The [official release](https://github.com/kjanat/actionlint/releases/tag/v1.17.1)
identifies asset `727138066`, `actionlint_1.17.1_windows_amd64.zip`,
3,197,299 bytes, SHA-256
`7a0e1a2466029df6b57e0e2690951a05339d05155fb7a4be80a8b14dc81586b8`.
The existing Pixi dependency graph and lock remain unchanged, including the
legacy parser package; the lint task now selects the supported native
executable explicitly. No rule, workflow, source cache restriction or other
QC task is excluded. No new platform, scheduler, writer or model is added.

The four-path compatibility amendment owns this plan, `pixi.toml`, the small
stdlib native runner and its focused tests. Authored transport fixtures
exercise checksum/size/member refusal, platform refusal, default native
arguments, exit propagation and temporary-file cleanup. They are not
Windows-native execution evidence. Independent source review, actual
checksum-verified Windows 1.17.1 execution of all repository workflows, and
the unchanged complete QC/Docs/privacy gates remain required on the final
candidate before ordinary receiving.

Original Docs run `52554006004` passed Vale with zero errors, warnings or
suggestions in 23 README/docs files; privacy run `52554005974` scanned all
seven changed files without findings or skips. Feature push observer run
`52553982058`, job `162603386345`, used the received controller at `47d11100`
and observed PR #40's exact head/base pair as clear. Its original artifact
`18157968544` has SHA-256
`8ff82f1bf5179bc0378616fe43ddaf80944d7b14cfc04ce7de380aae1e2abf69`.
It reports one repository, two controller API requests, no preparation,
handoff or model execution, and ephemeral state. This witness precedes the
compatibility amendment and default-branch receiving. It establishes no
direct PR-target, nondefault-target, private or universal coverage.

## Native compatibility result and test-style follow-through

The reviewed compatibility amendment was published at
`be5521cd9dba20852b8bd184bc7afa8f43c2bf76`, tree
`444b4062b64ff8f914eefaa78bf625c52039c9e3`. Actual Windows QC run
[52560696019](https://github.com/edithatogo/hpo-translations/actions/runs/52560696019)
tested merge `1a5e315f8d79191cdb6d3740799b567749dbb789` with that same tree.
Python 3.14.6 executed all 307 tests successfully in 7.391 seconds; translation,
Conductor and the remaining ontology/governance/drift checks passed.

The native workflow validator then verified and executed the declared Windows
asset: archive SHA-256
`7a0e1a2466029df6b57e0e2690951a05339d05155fb7a4be80a8b14dc81586b8`,
executable SHA-256
`6461c4d9596250325a7a9f3f147bbbeb562a4c99be9df2e4b35eadfd234a9ca2`.
It reported kjanat/actionlint 1.17.1 for Windows/amd64 and passed the unchanged
no-argument workflow validation, including the caller's cache restriction.
The following Ruff 0.15.18 task failed SIM117 in the new archive-budget test,
which nested two context-manager statements. Downstream format and type
checks were not reached. The original log SHA-256 is
`4d854beb195ffa6a063a96292f1700191d50f4ee558e4a7073a2402b1cf25596`;
the independent negative receipt SHA-256 is
`c0ee31e3d762276bc1963b930204047a60e89a53a6dadfa5c744b4501dae0ad5`.

The bounded correction combines those test contexts without changing the
assertion, execution order, native runner, caller, dependency graph or any
lint rule. The original failed run remains a negative result. Actual complete
QC, Docs and privacy on the final corrected source remain receiving gates.
Amended Docs run `52560695788` passed Vale for 23 README/docs files. Privacy
run `52560695808` completed all ten changed files with zero blocking findings
and one advisory email match on unchanged `pixi.toml` author metadata; that
advisory is retained, not suppressed. The feature observer `52560684986`
observed the exact amended PR head/base as clear, without preparation or
model execution. These observations still precede default-branch receiving.
