# Contributing to Brainova

[Türkçe](CONTRIBUTING.md)

Contributions can improve workflows, roles, documentation, fictional examples, language
packs or tool adapters. Describe a concrete user need and keep changes scoped to it.

## Source locations

- `brainova/kurallar.md`: shared behavior and user control.
- `brainova/formatlar.md`, `brainova/language.md`: artifact and language contracts.
- `brainova/roller/`, `brainova/akislar/`: shared instructions, maintained in Turkish.
- `brainova/katalog.json`: IDs, bilingual descriptions and command aliases.
- `brainova/locales/`, `brainova/sablonlar/en/`: helper messages and English templates.
- `.agents/skills/brainova/`: Codex routing skill.
- `.claude/agents/`, `.claude/commands/`, `.codex/agents/`: generated entries.
- `brainova.py`: readable terminal entry; `scripts/brainova.py`: shared state operations/JSON entry.
- `scripts/terminal.py`: read-only discovery, environment checks and text rendering; no model runner.
- `scripts/run-python.ps1`: Windows launcher that finds an existing Python 3.11+ installation.
- `scripts/pixel_agents.py`: optional Pixel Agents observer, independent of the core.

Change shared behavior once, then regenerate entries. Do not copy a separate role engine
into a translation. New roles must not silently become mandatory. See
[language contributions](docs/en/languages.md) for translation rules.

## Validate locally

Python 3.11+ and the standard library are sufficient:

```bash
python scripts/build_adapters.py
python scripts/build_adapters.py --check
python scripts/check_repo.py
python -B -m unittest discover -s tests -v
```

In Windows PowerShell, replace `python` with `.\scripts\run-python.ps1`, for example:
`.\scripts\run-python.ps1 -B -m unittest discover -s tests -v`.
Keep both READMEs and the relevant language guides aligned when updating documentation.
Describe Pixel Agents as an optional Claude observer, rather than a core or Codex requirement.

Test observable behavior: setup, user choices, existing-idea entry, missing-reviewer resume,
archive closure and language changes. Matching prompt wording is not proof of model behavior.
Real model tests consume account usage and are separate from CI; the
[live test record](docs/uyumluluk-kontrolu.md) states their scope and limits.

Use temporary directories. Do not use or publish private competitions, teams, graphs or
credentials. Public examples must be explicitly fictional. In a PR, explain the problem,
resulting behavior and actual validation. Specify the client/version and language tested.

Contributions use the [MIT license](LICENSE). Preserve third-party rights and attribution,
including the reference playbook.
