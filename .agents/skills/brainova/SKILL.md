---
name: brainova
description: Research competition briefs, generate or review ideas, and prepare presentation plans with the user in control. Yarışma, ideathon ve hackathon fikir akışlarını başlatır veya sürdürür. Use for competition work; do not use for changing this repository's code or documentation.
---

# Brainova

The repository root is three directories above this skill. Pass absolute repository/workspace
paths to subagents. First read [language policy](../../../brainova/language.md),
[shared rules](../../../brainova/kurallar.md) and [artifact formats](../../../brainova/formatlar.md).
Keep existing user decisions and the saved workspace language; do not ask answered questions again.
For new English requests use `init <slug> --language en`; for Turkish use `tr`, unless the user chooses otherwise.

Route the request to one shared workflow and read only that file:

| Request / İstek | Shared workflow |
|---|---|
| Start, read a brief, bring an existing idea / Başla | [yarisma-baslat](../../../brainova/akislar/yarisma-baslat.md) |
| Record individual/team capacity / Ekip | [ekip](../../../brainova/akislar/ekip.md) |
| Generate or combine ideas / Fikir üret | [fikir-uret](../../../brainova/akislar/fikir-uret.md) |
| Compare options or save my choice / Seçim | [fikir-ele](../../../brainova/akislar/fikir-ele.md) |
| Review an idea or resume missing reviewers / Değerlendir | [fikir-degerlendir](../../../brainova/akislar/fikir-degerlendir.md) |
| Presentation plan and Q&A / Sunum | [sunum-hazirla](../../../brainova/akislar/sunum-hazirla.md) |
| Where did I stop / Durum | [durum](../../../brainova/akislar/durum.md) |
| Explicitly requested knowledge graph / Hafıza | [hafiza](../../../brainova/akislar/hafiza.md) |

Example: `$brainova Start campus-demo in English. I already have an idea.`
Ask for the competition name if the slug is missing. Do not mix competitions. Show a short
starting summary instead of loading all 18 roles or all workflows at once. Shared source
instructions are currently Turkish; this must not force Turkish user-facing output.

Use `.codex/agents/` entries when available; IDs and descriptions are in the
[catalog](../../../brainova/katalog.json). If custom profiles are unavailable, give a general
subagent only the relevant shared role file. Without subagents, run roles sequentially and
state the independence limit. Do not change tool permissions, model or account settings.

Use the [state helper](../../../scripts/brainova.py) when Python is available. Otherwise follow
the same file/hash contract with available tools; never fabricate a hash. Keep machine metadata,
filenames and IDs stable, with report prose in the selected language. Pause for a required user
decision; continue routine work that is already authorized.
