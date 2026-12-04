# Brainova in the terminal

[Türkçe](../terminal.md)

The primary experience is a Claude Code or Codex session in this repository. Brainova
supplies shared workflows, roles and file/state continuity. No separate web interface,
Brainova account or model server is required.

## Setup

Install Git, your chosen AI tool and Python 3.11+ for the helper. You need only one AI
tool. The helper uses the standard library, with no package installation. Your tool's
account access and usage charges apply.

```bash
git clone https://github.com/alitalhagezgin/brainova.git
cd brainova
python --version
python brainova.py doctor --language en
```

In Windows PowerShell, if `python` is missing or opens Microsoft Store, use:

```powershell
.\scripts\run-python.ps1 brainova.py doctor --language en
```

The launcher tries real `python`, `python3`, `py -3`, then an existing `uv`-managed
Python 3.11+. It does not download Python or change PATH/execution policy. You can
replace `python` with `.\scripts\run-python.ps1` in the other commands in this guide too.
Installation guides:
[Python](https://www.python.org/downloads/), [Codex](https://learn.chatgpt.com/docs/cli),
[Claude Code](https://code.claude.com/docs/en/setup).

`doctor` checks shared sources, generated entries, local document links and CLI versions.
It makes no model calls and changes no account settings. Login, remaining quota, web
access and custom-subagent availability are not verified. Select just one tool with
`doctor --engine codex` or `doctor --engine claude`.

## Open your AI session

Run `codex` or `claude` in the repository root and sign in using that tool's own flow.
Enter this **inside the Codex conversation**, not PowerShell or Bash:

```text
$brainova Start campus-demo in English. I already have an idea.
My source is competition.pdf. I am working alone and have eight hours over two weeks.
I want to learn through a small physical trial, without developing a new app.
Prepare the brief and criteria, then show them for my approval.
```

In Claude Code, use `/start-competition campus-demo` and give the same information.
Provide your own source; the public fictional example is not your active competition.
You decide approval, idea selection, review scope and next steps.

## Everyday helper commands

Run these in your operating system terminal, without an AI session:

```bash
python brainova.py doctor --language en
python brainova.py list --language en
python brainova.py status campus-demo
python brainova.py status campus-demo --json
python brainova.py --help
```

`list` and `status` are read-only. Templates are excluded and linked directories are
skipped. Legacy work is not migrated automatically. Unreadable state records are reported
while other workspaces remain visible. Lists contain your workspace names; remove personal
information before attaching them to an issue.

The summary shows selected-report progress and the next step. After one of two reviewers
finishes, only the missing reviewer remains; after both, only the moderator; after synthesis,
archive closure may remain. Inspecting status does not execute those tasks. Return to
your AI session to continue. Use only one writer per competition at a time.

## Languages and machine output

Readable output follows the saved workspace language; `list` and `doctor` default to
Turkish. `--language en` overrides only the display. It does not change the workspace
language or translate existing artifacts. Changing future output language is separate:

```bash
python brainova.py status campus-demo --language en
python brainova.py language campus-demo en
```

`init ... --language en` creates an English workspace without calling models or approving
the brief. It never overwrites an existing directory. Normally, let the AI tool initialize
your workspace instead of running `init` separately.

The root entry defaults to readable text. `scripts/brainova.py` keeps its JSON default.
Both use the same operations. Select `--json` or `--text` as needed. `--root`, `--language`
and format flags work before or after the command. JSON keys, role IDs and paths stay
unchanged; JSON `next` retains the workspace language.

Exit codes: `0` command succeeded; `1` operation error, failed environment check or
unreadable/skipped workspace; `2` invalid usage. JSON operation errors are
`{"error": "..."}` on `stderr`; argument errors use argparse usage text. `list` can emit
partial results and `doctor` its checks on `stdout` while returning `1`. Successful
`status` does not imply approval or project completion.

## Scope

The helper is not a standalone model runner. Agents, parallelism and web access depend
on your Claude Code/Codex environment. Preserve completed work when quota or access stops
a session, then continue the missing step when access is available. Permissions and
accounts are not broadened automatically. Live tests consume account usage separately.

See the [quickstart](getting-started.md) and [actual test record](../uyumluluk-kontrolu.md).
Local verification used Windows. CI targets Windows/macOS/Linux with Python 3.11/3.13;
defining a matrix does not establish a successful run on every target.
