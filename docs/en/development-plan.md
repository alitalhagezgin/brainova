# Brainova development plan

[Türkçe](../gelisim-plani.md) · [README](../../README.en.md)

Last updated: **2026-12-04**

Goal: Prepare the first general-use release in which someone cloning the repository
can safely start their own competition work and remain in control of decisions.

This document preserves the plan and progress between sessions. Saving the plan does
not mean its implementation tasks are complete. The user's current request determines
which work to carry out.

## Resume point

- **Status:** Phase 1 is in progress; the clean copy, PowerShell launcher and six remote CI checks passed.
- **Current phase:** 1 — Stabilize the current version.
- **Next task:** Prepare initial release-candidate notes describing supported scope
  and known limits. Integration is tracked in [PR #1](https://github.com/alitalhagezgin/brainova/pull/1).
- **Baseline validation:** 66 automated tests, 52 generated entries and document-link
  checks passed. This is not a remote CI result or live certification of every platform.
- **Existing foundation:** Shared core, Claude Code/Codex entries, English/Turkish use,
  terminal helpers, Windows PowerShell launcher and optional Pixel Agents observer.
- **Live-test scope:** See the [compatibility record](../uyumluluk-kontrolu.md).
- **Integration validation:** [Clean-copy, PowerShell and GitHub CI record](../test-sonuclari/2026-12-04-integration.json).

In a new Codex session, you can say:

```text
Read docs/en/development-plan.md. Check the current code and Git status,
then continue from the recorded resume point.
```

As work is completed, check the relevant item, verify the completion criterion and
record the next concrete task here. Update both language versions together, including
validation evidence and remaining limits. Do not present an earlier check as a fresh run.

## Implementation order

| Order | Phase | Completion criterion |
|---|---|---|
| 1 | Stabilize the current version | Setup works in a clean clone; actual CI results are recorded. |
| 2 | Workspace data reliability | Interruptions and conflicting operations do not silently lose data; recovery is tested. |
| 3 | First terminal experience | A new user can prepare a workspace and make the first request inside the correct AI session. |
| 4 | Agent output quality | Recorded examples assess content quality alongside format checks. |
| 5 | Validate open-source use | Initial user problems are addressed; an external contributor can complete a small change. |
| 6 | Expand according to need | Additions meet concrete user needs with verified support. |

## 1. Stabilize the current version

- [x] Review pending changes and separate them into understandable change groups.
- [x] Verify setup and first use in a clean copy containing only public files.
- [x] Exercise the Windows PowerShell launcher with environments including real Python and Store aliases.
- [x] Run the GitHub CI matrix on Windows/macOS/Linux with Python 3.11/3.13; record actual results.
- [ ] Prepare initial release-candidate notes covering support and known limits.

**Deliverable:** A reproducible initial release candidate with recorded checks.
Clean-copy testing must not depend on the user's existing competitions or machine-specific settings.

**2026-12-04 progress:** Shared core/tool entries, terminal/language helpers, optional
Pixel Agents and documentation were grouped for review in one integration PR. The 190
public indexed files were audited. An export from the index passed 66 tests, 52 entry
checks, document checks, `doctor`, an empty workspace list, English initialization and
both status entries. PowerShell 5.1 and 7 passed Store-alias/uv fallback, real Python on
PATH and missing-runtime checks. All six GitHub CI matrix cells passed. The
[integration record](../test-sonuclari/2026-12-04-integration.json) identifies the tested
commit and actual CI run. No new model calls were made.

## 2. Workspace data reliability

- [ ] Detect concurrent operations changing the same workspace state and stop conflicting operations safely.
- [ ] Strengthen existing atomic writes against temporary-file collisions and process interruptions.
- [ ] Report corrupt or missing state fields clearly; do not guess repairs to user data.
- [ ] Develop and verify a backup/restore path to a private location chosen by the user.
- [ ] Test round closure, cancellation and interruption recovery with these behaviors.

**Deliverable:** Workspace data that survives conflicts or interruptions and can be restored.
Protecting shared state must not unnecessarily prevent different agents from writing
their own report files in parallel. Round archives do not replace a separate backup against device loss.

## 3. First terminal experience

- [ ] Design brief interactive setup guidance on top of the existing helpers.
- [ ] Clarify tool, language and workspace-location choices while preserving the user's goals.
- [ ] Improve `doctor` and other errors with actionable next steps in the chosen language.
- [ ] Clearly distinguish shell commands from requests entered inside Claude/Codex conversations.
- [ ] Check that a new user can move from setup to the first workspace without assistance.

**Deliverable:** Terminal onboarding that resolves observed points of confusion.
The helper should reuse existing shared state operations; model execution stays in the chosen AI session.

## 4. Measure agent output quality

- [ ] Expand English Claude checks across setup, review and resume scenarios.
- [ ] Test priority generator, CTO, target-user, moderator and presentation roles in separate contexts where supported.
- [ ] Assess adherence to user decisions, separation of sources/assumptions and fit to actual capacity.
- [ ] Verify that interruption recovery resumes only missing work and preserves valid files.
- [ ] Record automated format checks, human content review and actual model tests separately.

**Deliverable:** A quality record identifying which tool, language and role behaviors were actually tested.
Live tests use small scenarios with time and usage limits. Simulated perspectives,
plans and unverified numbers are not treated as actual field findings.

## 5. Validate open-source use

- [ ] Plan clean-setup and first-use trials with 3–5 volunteers.
- [ ] Record and prioritize common problems, then verify the relevant fixes.
- [ ] Prepare a PR template and small tasks suitable for outside contributors.
- [ ] Document upgrades, version compatibility and preservation of existing workspace files.
- [ ] Verify that an external contributor can complete a small change using local checks.

**Deliverable:** An initial general-use release with usage and contribution paths tried by real people.
Feedback examples must exclude private competitions, sessions and account information.

## 6. Expand according to need

- [ ] Select concrete needs from feedback and turn them into small development packages.
- [ ] Evaluate requested adapters against the [shared support contract](../arac-destegi.md).
- [ ] Develop output-sharing/export options in response to actual usage needs.
- [ ] Maintain Pixel Agents version compatibility through separate checks.
- [ ] Consider Codex visualization only when suitable support is available and verified in an actual session.

**Deliverable:** Additional integrations that address verified needs while preserving the shared core.
The terminal remains the primary experience, with Pixel Agents as an optional observer.
New integrations do not replace user decisions, brief approval or round state.

## Proposed milestones

| Target version | Condition |
|---|---|
| `v0.1.0-alpha.1` | First release candidate meeting phase 1 criteria |
| `v0.1.0` | First general-use release meeting phases 1–5 criteria and user-trial requirements |
| Later releases | Determined by validated needs from phase 6 |

These names are proposals, not published releases or promised dates. See the
[contribution guide](../../CONTRIBUTING.en.md) for validation commands and contribution practices.
