# Optional visual tracking with Pixel Agents

[Türkçe](../pixel-agents.md)

Brainova keeps its terminal workflow. [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents)
is a third-party local office view of Claude Code sessions and subagent activity. It
does not manage competition rules, brief approval, idea selection or round completion.
Brainova files and `durum.json` remain the source of actual progress.

This integration is optional; ordinary Brainova use does not require Node or Pixel Agents.

## Scope

The observer pins Pixel Agents **1.6.0**, requires **Node.js 20+**, and targets Claude Code.
Codex support is on the upstream roadmap; this integration does not visualize Codex.
The embedded terminal is disabled. Claude runs in your own terminal, while Pixel Agents
watches saved JSONL transcripts. Keep “Instant Detection (Hooks)” and “Watch All Sessions”
off for this initial integration. Sequential perspectives in one context are not two
independent agents. See the [upstream README](https://github.com/pixel-agents-hq/pixel-agents#readme)
and [provider contract](https://github.com/pixel-agents-hq/pixel-agents/blob/main/core/src/provider.ts).

## Install and watch

In Windows PowerShell, from the repository root:

```powershell
.\scripts\run-python.ps1 scripts/pixel_agents.py install
.\scripts\run-python.ps1 scripts/pixel_agents.py watch --port 3100
```

The launcher looks for a real Python 3.11+ on PATH or through Python Launcher, then
tries an existing runtime managed by `uv`. It skips Microsoft Store aliases. It does
not download Python, change PATH or change PowerShell execution policy. If Pixel Agents
is already installed on this machine, use `watch` directly.

On other systems with a working `python` command:

```bash
python scripts/pixel_agents.py install
python scripts/pixel_agents.py watch --port 3100
```

Installation goes to your user tools directory, outside the repository. npm lifecycle
scripts and optional native terminal dependencies are omitted. No repository `node_modules`,
`package.json` or mandatory Node dependency is added. An existing matching version is reused;
the helper never upgrades automatically.

- Windows: `%LOCALAPPDATA%/Brainova/tools/pixel-agents/1.6.0/`
- Other systems: `$XDG_DATA_HOME/Brainova/tools/pixel-agents/1.6.0/` or
  `~/.local/share/Brainova/tools/pixel-agents/1.6.0/`

For a fresh Pixel setup, `~/.pixel-agents/config.json` gets observer defaults: hooks,
global session scanning and permission bypass are off. Existing configuration is never
overwritten. If existing preferences conflict, the helper explains why; change them
through Pixel Agents' own settings. This integration does not install hooks or a status
line into Claude's `~/.claude/settings.json`.

Open the printed local URL. In another terminal, open `claude` in the same Brainova root
and use the normal workflow. For an already approved brief and selected card, for example:

```text
/review-idea campus-demo
Use only CTO and target user as separate subagents.
Stop when both reports are ready; do not run the moderator yet.
```

If starting fresh, follow the [quickstart](getting-started.md) first. Pixel Agents does not
replace approvals or require extra roles just to populate the office.

Stop the observer with `Ctrl+C`; Claude in your own terminal is a separate process.
Choose another `--port` if needed, or omit it for an available port. Use
`watch --workspace <repository-root>` for another Brainova copy, not a competition subfolder.

On Windows, start Claude and the observer from the same canonical repository path.
Mixing 8.3 short names such as `ALITAL~1` with long names can produce different Claude
project-transcript directories. The helper resolves its own path; use the full long path
in the other terminal too. The pilot's initial failed attempt is retained in the record.

## Limitations and local records

Transcript-based activity can lag. Normal Claude session persistence is required;
`--no-session-persistence` is not covered. A live fictional pilot may appear in Claude
history. An idle character does not mean Brainova has accepted a report. Check actual work:

```bash
python brainova.py status campus-demo
```

With the PowerShell launcher: `.\scripts\run-python.ps1 brainova.py status campus-demo`.

Tool permission requests are distinct from brief/idea approval. User decisions remain in
the terminal workflow. This does not restore a separate Brainova document/decision UI.

Pixel Agents stores its preferences, office layout, token and observer state under
`~/.pixel-agents/`; none belongs in this repository. The printed `?token=` URL can grant
settings access, so do not attach it to issues. A tokenless local URL opens “View only”.
Raw transcripts can contain private information; publish sanitized summaries only.

The [compatibility record](../uyumluluk-kontrolu.md) separates actual model/browser tests
from helper checks. The two-role pilot does not certify Codex, other operating systems,
hook mode or all 18 roles. Shared Brainova rules and adapters remain unchanged.
