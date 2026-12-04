# How Brainova works

[Türkçe detailed explanation](../nasil-calisir.md) · [English home](../../README.en.md)

Brainova organizes the research, options and decisions involved in preparing a competition
project. You provide sources and goals. It can generate options, review your existing idea
or prepare a presentation. You decide what to choose, reject and do next. Its working record
lives in files, so the origin of an idea and the reasons for changes remain inspectable.

## What actually runs

Claude Code or Codex reads instructions, uses available tools, calls the selected model and
writes artifacts. Brainova is not a permanently running server or an API orchestrator for
every provider. The AI tool supplies model/account access. The Python helper checks files
and state; running it alone does not generate an idea or call a model.

The primary experience is a Claude Code or Codex terminal session. `python brainova.py`
provides readable helper output: `doctor` checks local files/CLI versions, `list` discovers
workspaces and `status <slug>` summarizes progress. It does not launch models. The older
`scripts/brainova.py` entry keeps its JSON default, using the same operations. See the
[terminal guide](terminal.md).

In Windows PowerShell, `.\scripts\run-python.ps1 brainova.py doctor --language en`
runs the same helper with an existing Python 3.11+. The launcher skips Microsoft Store
aliases and can find an installed runtime through `uv`; it does not download Python or call a model.

Eighteen roles do not mean eighteen trained models or mandatory calls. A role gives a
general-purpose model a bounded perspective. The CTO considers feasibility, the target
user adoption, and the moderator the relationship between reviews. Separate subagent
contexts can preserve some independence. Sequential execution has weaker independence.

## One core for two tools

Shared sources live in `brainova/`: `kurallar.md` contains rules, `formatlar.md` the artifact
format, `roller/` roles and `akislar/` workflows. `katalog.json` identifies them and
`language.md` governs output language and machine metadata.

Claude uses `CLAUDE.md`, slash commands and `.claude/agents/`. Codex uses `AGENTS.md`, the
repository `brainova` skill and `.codex/agents/`. Their small entry files point to the same
sources. English and Turkish command names are aliases, not separate workflow engines.
`scripts/build_adapters.py` generates entries and checks that they remain synchronized.

The shared instruction source is currently Turkish; this does not require Turkish output.
The saved workspace language controls new user-facing prose.

## Establish context and choose a route

First provide the competition source, goal, time available and starting point. A source
can be a PDF, readable link, pasted text or your own brief. Missing sources are requested
rather than invented. Your own brief is not presented as official competition rules.

A slug such as `campus-demo` identifies `yarismalar/campus-demo/`. It uses lowercase ASCII
letters, digits and hyphens; the human title and writing language do not have that limit.
Other competitions keep separate goals, teams and artifacts.

The analyst creates `01-brief.md` and `01-rubrik.md`: themes, deliverables, schedule,
constraints, open questions, comparison criteria and weights. Official facts and estimates
are distinguished. You check and approve this context before later work depends on it.

| Starting point | What follows |
|---|---|
| Need ideas | Selected generators, optional hybrids, comparison, your selection |
| Have an idea | Save a complete card, then use selected reviewers |
| Need a presentation | Confirm the context/card and prepare presentation artifacts |

Generating a pool and scoring dozens of alternatives are not requirements for an existing
idea. Review can also be consciously skipped before presentation work.

## Generate and compare options

The problem hunter examines stakeholder pain; the technology explorer relevant technology;
the analogy role mechanisms in distant fields; the business-model role value/payment;
the joker challenged assumptions. Normal generators do not read each other's output.
An optional hybrid round combines completed ideas while retaining their source IDs.

Short scopes are valid. Two roles with one idea each are not an incomplete five-role run.
The initial suggestion is three generators, three ideas each and no hybrids; you can change it.

Cards describe the problem, solution, user, difference, rubric fit, achievable trial,
one-sentence explanation, demo, goal, advantage and main risk. The curator merges active
ideas, preserves source IDs and normally keeps no more than twenty pool cards.

The jury simulator scores each approved criterion from 1 to 5 with reasons. The weighted
total is `sum(score / 5 × weight)`, on a 0–100 scale. This is a comparison, not an actual
jury result or a probability of winning. You can choose a lower-scoring option because it
fits your time or goal, or bring a card from outside the pool. Your choice is saved in `05-secim.md`.

## Review and synthesis

Available perspectives are jury member, target user, investor, CTO, competitor researcher,
devil's advocate, and regulation/ethics. Choose all or a subset. Each reviews the specified
card. Technical feasibility does not establish demand; a simulated persona is not a real interview.

A round fixes the input filename/hash, selected reviewers and target synthesis. The
moderator identifies agreement, disagreement and concrete improvements in a new
`07-sentez-vN.md`. It does not silently replace your choice. Changes identify their source
role and decision status. Suggestions remain proposals until accepted; locked constraints remain.

If progress needs a measurement, institutional answer or user interview, another text-only
round cannot supply it. You decide whether to investigate, revise, review again or present.

## State and interruption recovery

`00-yonelim.md` records direction, `00-ekip.md` actual capacity, `durum.json` operation state
and `durum.md` a readable view. Another conversation can inspect them without relying on
the old chat's memory. SHA256 detects changed contents even when filenames stay the same.
Brief/rubric approval is content-bound, too.

After one of two reviewers finishes, another session runs only the missing reviewer.
After both finish, only the moderator remains. After synthesis is written, only archive
closure may remain. Changed input or rubric contents require resolving the context.

Closing a round copies the input, reports and synthesis to `06-degerlendirme/arsiv/tur-N/`.
Later live reports can change while those copies remain intact. Local history is not a
backup against device loss.

## Language, presentations and privacy

Workspace language is `en` or `tr`. Templates, the state view, helper messages and new prose
follow it. Switching language preserves old artifacts and decisions. Paths, IDs and JSON
keys stay stable. New reports use fixed English machine metadata with localized bodies;
existing Turkish reports remain readable without migration.

The presentation architect prepares slides, demo, speech, materials and rehearsals; the
Q&A coach prepares likely questions and honest answers from the same card. Outputs in
`08-sunum/` are plans, not automatically a PowerPoint/PDF. A changed card makes older
presentation artifacts stale. Planned features or simulated results are not presented as real achievements.

Private competitions are excluded from Git; shared fictional examples live in `ornekler/`.
Keep a separate backup. Git exclusion does not make AI processing offline; the chosen
tool's data settings apply. Optional jury calibration compares sourced historical projects;
optional graphify maps relationships. Neither is required or a source of current approvals.

## Optional visual activity

[Pixel Agents](pixel-agents.md) provides a local browser-based office view of Claude
sessions and actual subagent activity. It observes saved transcripts without managing
Brainova approvals, roles or round state. This integration does not visualize Codex.
Installation stays outside the repository and additionally requires Node.js 20+;
ordinary Brainova use does not. The embedded terminal, hooks and global session scanning
remain off. An idle character is not proof that a Brainova report is complete: use the
saved files and `status` helper to check actual progress.

Use the [quickstart](getting-started.md) or inspect the
[fictional English workspace](../../ornekler/campus-sharing-en/README.md).
