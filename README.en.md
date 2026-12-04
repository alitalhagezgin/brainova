# Brainova

[Türkçe](README.md) · **English**

**Develop your competition project with your own decisions.**

Brainova is an open-source working system for ideathons, hackathons and innovation
competitions, built around the terminal. Through Claude Code or Codex, it provides
shared workflows for research, idea generation, expert review and presentation planning.

Use your own competition source, goals and schedule. You can work alone or with a team.
You choose the idea, the roles to involve and the next step.

**Claude Code + Codex · 18 expert roles · English + Turkish · MIT**

## How it works

Claude Code or Codex reads the shared rules and selected workflow in `brainova/`, runs
the required roles and writes results to local files. Your chosen tool supplies model
and account access; Brainova does not require its own API key.

```text
Competition source → Brief and criteria → Your approval → Your chosen route
```

| Starting point | Possible route |
|---|---|
| I need ideas | Generate → compare → you choose → develop |
| I have an idea | Save your card → run selected reviewers → consider suggestions |
| I need a presentation | Confirm context and card → prepare a presentation plan and Q&A |

You can limit the scope, choose a lower-scoring idea or reject a suggestion. Scores
support decisions; simulated user perspectives are not actual interviews or pilot results.

## Quickstart

You need Git, a working installation/account for **Claude Code or Codex**, and **Python
3.11+** for terminal helpers. Python helpers use only the standard library. You need
only one AI tool; its access and usage charges apply.

```bash
git clone https://github.com/alitalhagezgin/brainova.git
cd brainova
```

**Windows PowerShell:**

```powershell
.\scripts\run-python.ps1 brainova.py doctor --language en
```

The launcher searches real Python/Python Launcher installations, then an existing runtime
through `uv`. It skips Microsoft Store aliases without downloading Python or changing
PATH or PowerShell execution policy. If no suitable Python is installed, it reports that.

**macOS / Linux, or an environment with a working Python command:**

```bash
python3 brainova.py doctor --language en
```

`doctor` checks local files and CLI versions. Verify login, quota and model access in
your AI tool's own session. Add `--engine claude` or `--engine codex` to check only that tool.

Then open your chosen tool from the same repository root:

| Tool | Run in your terminal | Enter in the tool's conversation |
|---|---|---|
| Claude Code | `claude` | `/start-competition campus-demo` then describe your goal in English |
| Codex | `codex` | `$brainova Start campus-demo in English. I already have an idea.` |

Provide your source file or URL, goal, available time and individual/team capacity:

```text
My source is competition.pdf. I am working alone and have eight hours over two weeks.
My goal is to learn through a small physical trial. I do not want to build an app.
Prepare the brief and evaluation criteria, then show them for my approval.
```

`$brainova` and slash commands belong inside the AI tool's conversation, rather than
PowerShell/Bash. Neither graphify nor jury calibration is required to start.

## Expert roles and multiple agents

The 18 roles include a competition analyst, problem hunter, analogy specialist, CTO,
target user, competitor researcher, moderator and presentation architect. Choose only
the roles you need. Once the brief is approved and your card is selected, for example:

```text
Use only CTO and target user as separate subagents.
Stop when both reports are ready; do not prepare the synthesis yet.
```

Separate contexts and parallel execution depend on your tool's capabilities and
permissions. Without subagents, roles can run sequentially with weaker independence.
Brainova does not include a server that runs different providers' model APIs itself.

English Claude commands: `/start-competition`, `/team`, `/generate-ideas`, `/compare-ideas`,
`/review-idea`, `/prepare-presentation`, `/status`, optional `/memory`. Turkish aliases
remain available. In Codex, use `$brainova` or natural language for the same workflows.

## Resume your work

Use `/status campus-demo` in Claude or `$brainova Where did I stop in campus-demo?` in
Codex. Saved state identifies missing reviewers, moderator work or archive closure.
You choose whether to start another round.

To inspect local state without an AI session, in Windows PowerShell:

```powershell
.\scripts\run-python.ps1 brainova.py list --language en
.\scripts\run-python.ps1 brainova.py status campus-demo
.\scripts\run-python.ps1 brainova.py status campus-demo --json
```

On other systems, replace `.\scripts\run-python.ps1` with `python3`. `list` and `status`
are read-only: they do not call models or record approvals. `durum.json` is the state
record and `durum.md` its readable view. Use one writer per competition at a time.

Start a workspace in English or Turkish; an explicit language choice takes priority.
For existing work, say “Continue in English” or run
`.\scripts\run-python.ps1 brainova.py language campus-demo en` in PowerShell. Changing
language preserves decisions and archives without automatically translating older files.
Paths, role IDs and JSON keys stay stable. Shared role/workflow instructions are currently
maintained in Turkish; new user-facing prose follows the saved workspace language.

## Optional visual tracking: Pixel Agents

[Pixel Agents](docs/en/pixel-agents.md) shows Claude Code sessions and actual subagent
activity in a local browser-based pixel office. Brainova keeps its terminal workflow;
this extra view does not manage competition decisions or workflow state.

The integration pins **Pixel Agents 1.6.0** and additionally requires **Node.js 20+**.
Ordinary Brainova use does not require Node or Pixel Agents. In Windows PowerShell:

```powershell
.\scripts\run-python.ps1 scripts/pixel_agents.py install
.\scripts\run-python.ps1 scripts/pixel_agents.py watch --port 3100
```

Open the printed local URL and start Claude in another terminal from the same repository
root. Installation stays outside the repository in your user tools directory. This
integration watches saved Claude transcripts with the embedded terminal, hooks and global
session scanning disabled. **It does not visualize Codex activity.** See the
[Pixel Agents guide](docs/en/pixel-agents.md) for other systems and setup details.

## Files and privacy

| Location | Contents |
|---|---|
| `brainova/` | Shared rules, roles, workflows, language packs and artifact formats |
| `.claude/`, `.codex/`, `.agents/` | Claude Code and Codex entries |
| `brainova.py`, `scripts/` | Local state, validation and optional tool helpers |
| `yarismalar/<slug>/` | Your sources, goals, decisions and outputs |
| `yarismalar/_sablon/`, `ornekler/` | Shared starter documents and fictional examples |
| `docs/` | Usage, contribution and validation guides |

Personal competitions and generated graphs are excluded from Git by default. Keep a
separate backup; Git does not back up private workspaces. Content read by the AI tool may
be processed by its service. Pixel Agents' local preferences and access tokens also stay
outside the repository.

## Guides

- [Development plan and resume point](docs/en/development-plan.md)
- [Your first competition](docs/en/getting-started.md)
- [Terminal commands, setup and environment checks](docs/en/terminal.md)
- [Pixel Agents visual tracking](docs/en/pixel-agents.md)
- [How Brainova works](docs/en/how-it-works.md)
- [English, Turkish and language contributions](docs/en/languages.md)
- [Completed English fictional example](ornekler/campus-sharing-en/README.md) · [Turkish example](ornekler/kampus-paylasim/README.md)
- [Tool support and adding adapters (Turkish)](docs/arac-destegi.md)
- [Advanced use: calibration and graphify (Turkish)](docs/ileri-kullanim.md)
- [Troubleshooting (Turkish)](docs/sorun-giderme.md) · [Data and sharing (Turkish)](docs/veri-ve-paylasim.md)

## Support and contributions

Automated checks cover shared entries, file formats and state continuity. Separate
Windows live tests cover selected Turkish Claude/Codex scenarios, a limited English Codex
run and a two-role Claude/Pixel Agents pilot. The [test record](docs/uyumluluk-kontrolu.md)
documents scope and limits; it does not certify every role or platform.

See the [contribution guide](CONTRIBUTING.en.md) for workflow/role improvements, bug fixes,
translations, fictional examples and new tool adapters. The [changelog](CHANGELOG.md)
records completed changes.

[MIT license](LICENSE). The [winning-pattern reference](referans/kazanan-oruntuler.md)
adapts Ved Thakar's “The Hackathon Winners Playbook”; the original work retains its rights.
References do not override competition requirements or your goals.
