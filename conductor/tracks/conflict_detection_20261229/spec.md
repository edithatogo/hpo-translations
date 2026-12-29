# Read-only conflict detection specification

## Problem and boundary

The owner fork has active QC, documentation and privacy workflows but no
canonical conflict-detection caller at source
`f76a491ca7e21e47003cf354827139ad14f2705d`, tree
`c40aba7ec32c19848c39ab9f9e76571fa1a404cf`.

Add one read-only caller with both reusable-workflow and source pins set to
the received Repository Standards revision
`47d11100b2be3174c9f00d2031e532e3171eb304`. Reuse the existing renderer and
controller. All branch pushes, completion of `QC`, `Docs`, or
`Privacy and secrets`, daily catch-up and manual dispatch wake the observer.
It reads current PR identities and retains bounded deterministic observations
and preparation artifacts under the existing controller policy.

## Acceptance

- **Must:** preserve the two immutable pins, contents and PR read permissions,
  concurrency, resource limits, negative results and original artifact identities.
- **Must:** retain existing QC, Docs, privacy, translation and source-governance
  gates. Fresh exact-source hosted checks and maintainer review precede merge.
- **Must:** record default-branch installation separately from actual successful
  reconciliation steps and original artifacts.
- **Should:** witness post-receiving push and CI-completion execution.
- **Could:** collect later schedule, manual and nondefault-target samples.
- **Won't:** install PR-target events, change Actions settings or protections,
  execute consumer PR code, enable a model or writer, ingest ontology payloads,
  promote translations or claim estate or scientific qualification.

The central wakeup-audit CLI currently excludes fork repositories. Preserve
that limitation. A native source/run/job/artifact packet can witness this
owner fork without relabelling it as a non-fork or claiming CLI coverage.
Cross-repository PR heads retain the controller's existing owner-route hold.

## Event and evidence flow

```mermaid
flowchart TD
    P["All-branch push"] --> O["Pinned read-only observer"]
    C["QC, Docs or privacy completion"] --> O
    S["Scheduled or manual catch-up"] --> O
    O --> A["Original bounded artifacts"]
    A --> R["Independent receiving review"]
    R --> E["Scoped event receipt"]
```

The observer grants no merge authority. Existing ordinary PR checks and
maintainer receiving continue to govern source changes independently.
