# Workspace language and report contract

Brainova currently provides Turkish (`tr`) and English (`en`) language packs.
Use the user's explicit language preference first. For a new workspace without an explicit
preference, use the language of the user's request: English requests start with `en`,
Turkish requests with `tr`. Ask only when ambiguous. Existing workspaces keep their saved
`durum.json` language; old records without that field default to Turkish for compatibility.

Start with `python scripts/brainova.py init <slug> --language en`, or change future output
with `python scripts/brainova.py language <slug> en`. Record the same preference in
`00-yonelim.md`. A language change alone does not translate existing artifacts, rewrite
reports, change approval hashes or start another review. Never overwrite private work to
localize it. Translate existing documents only when requested; changed brief/card content
must follow the usual approval and freshness rules.

Pass the saved language to every role. User-facing prose, idea cards, report headings,
briefs, presentation text and questions use that language. The shared role/workflow sources
are maintained in Turkish; this is not a requirement to produce Turkish output.

## Stable identifiers

Keep filenames, folder names, role IDs, idea IDs, JSON keys, SHA256 values and internal
stage codes unchanged. English route aliases map to the existing identifiers:
`discover` → `kesif`, `existing-idea` → `fikrim-var`, `presentation` → `sunum`.
English Claude commands are aliases of the same workflows; they do not duplicate logic.

## Report metadata

New reports in either language start with these stable English machine labels. Do not
translate the labels or the `Verdict` enum. Localize all prose below the header.

```markdown
**Input:** 05-secim.md
**Input SHA256:** <actual SHA256 supplied by the orchestrator>
**Round:** 1
**Date:** YYYY-MM-DD
**Verdict:** conditional
**Score:** 7/10

## Decision
Conditional — explain in the chosen language.
```

`Verdict` is exactly `strong`, `conditional` or `weak`. Score is 0–10; use a decimal point
in new machine metadata. All selected reports must refer to the same input, hash and round.
The helper reads existing Turkish headers and legacy Turkish/English decision sections too;
never rewrite old reports merely to modernize their labels. Contradictory bilingual metadata
is invalid. A valid header does not replace the full report sections in the shared format.

New synthesis headers: `Round`, `Input`, `Input SHA256`, `Date`.
New presentation headers: `Source card`, `Input SHA256`, `Date`.
The historical Turkish labels remain readable. Changing visible headings must not prevent
resuming or archiving a round.

Only `tr` and `en` have packaged templates and helper messages today. Other model-generated
output languages can be requested, but their end-to-end behavior is not claimed as packaged
language support. Document a new pack and test it before advertising it.
