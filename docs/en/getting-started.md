# Your first competition

[English home](../../README.en.md) · [Türkçe](../baslangic.md)

Open the repository in Claude Code or Codex. Use one writer per competition at a time.
Different competitions have independent directories.

Run `python brainova.py doctor --language en` to check local files and CLI versions,
then open `claude` or `codex`. Enter the requests below inside that tool's conversation,
not your operating system shell. The helper does not call a model or verify account quota.

In Windows PowerShell, use `.\scripts\run-python.ps1 brainova.py doctor --language en`.
You can replace `python` with the same launcher in other commands below. See the
[terminal guide](terminal.md) for setup details.

## Describe your starting point

In Codex, for example:

```text
$brainova Start campus-demo in English. My source is competition.pdf.
I am working alone and have eight hours over the next two weeks.
My goal is to learn through a small physical trial. I already have an idea:
a fixed-time book-sharing desk, with no software and no personal data collection.
```

In Claude Code, use `/start-competition campus-demo` and give the same information.
Starting without an idea or directly with a presentation is also supported.

The assistant creates a private workspace, reads the actual source and prepares a brief
and rubric. Unknown requirements remain unknown. Review the official/estimated distinction,
change the weights if appropriate, then approve. Your approval is tied to those file contents.

You can provide a PDF, readable URL, pasted text or your own brief. If a URL/PDF cannot be
read, provide its text. Your own brief is not presented as official competition rules.

## Keep control

- “Use only the problem hunter and analogy roles, one idea each.”
- “I choose H-02 even though H-01 scored higher.”
- “Review with CTO and target user only.”
- “I reject the mobile app suggestion; keep the physical scope.”
- “Skip another review round and prepare a three-minute presentation.”

These are decisions, not hints that the system may silently reverse. The assistant records
your direction in `00-yonelim.md` and the decision log. It explains conflicts with actual
competition requirements. It does not turn a model score into your selection.

## Find your files

| Path | Meaning |
|---|---|
| `00-kaynak/` | Source documents and URL/text notes |
| `00-yonelim.md` | Goal, scope, output language and decisions |
| `00-ekip.md` | Individual/team capacity |
| `01-brief.md`, `01-rubrik.md` | Competition brief and evaluation rubric |
| `02-fikirler/`, `03-havuz.md`, `04-puanlama.md` | Generated ideas, pool and comparison; optional for existing ideas |
| `05-secim.md` | Your selected or existing idea card |
| `06-degerlendirme/` | Selected review reports and round archives |
| `07-sentez-vN.md` | Proposed synthesis versions |
| `08-sunum/` | Presentation plan and Q&A, not automatically a slide deck |
| `durum.json`, `durum.md` | State record and readable state view |

The Turkish filenames are stable identifiers. The content is in English when the workspace
language is `en`. You do not need to rename folders or learn Turkish to make requests.

## Resume and change language

Use `/status campus-demo` or `$brainova Show the status of campus-demo`.
If one reviewer is missing, only that reviewer runs. If reports are complete, only the
moderator remains. If synthesis exists, the remaining work may just be archive closure.
Changing the input or rubric during a round requires resolving the changed context.

```bash
python scripts/brainova.py language campus-demo en
python brainova.py list --language en
python brainova.py status campus-demo
```

The readable summary shows selected-report progress, missing roles and the next step.
Add `--json` for machine output. The existing `scripts/brainova.py` entry still defaults
to JSON. See the [terminal guide](terminal.md).

Language changes preserve old files and approvals. They do not automatically translate
the brief, generate a new card or create a new round. Translating an existing approved
document changes its content and therefore follows normal approval/freshness rules.

## If something is unavailable

No web access: work from supplied documents and label unverified claims.
No subagents: roles may run sequentially, with reduced independence.
No Python: the assistant can follow the same file contract with available tools;
it must not invent hashes. Model/account limitations belong to the selected AI tool.
Special agent profiles may require the tool's normal project trust/setup.

See the [fictional English example](../../ornekler/campus-sharing-en/README.md)
and [language guide](languages.md). Personal work is excluded from Git; back it up privately.

For a visual view of Claude's actual subagent activity, optionally enable
[Pixel Agents](pixel-agents.md). It is not required for the competition workflow and
does not show Codex activity through this integration.
