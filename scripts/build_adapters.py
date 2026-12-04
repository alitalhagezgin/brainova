"""Generate thin Claude Code / Codex entrypoints from the shared Brainova catalog."""
from pathlib import Path
import argparse
import json
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
MARKER = '<!-- Üretilmiştir: python scripts/build_adapters.py. Ortak kaynağı düzenleyin. -->'


def role_instructions(name):
    return (f'Brainova role: {name}. From the supplied repository root, read '
            'brainova/language.md, brainova/kurallar.md and brainova/formatlar.md, then '
            f'brainova/roller/{name}.md. Follow the saved workspace output language and '
            'the exact input, hash, round, mode and output path supplied by the caller. '
            'Shared instructions may be Turkish; user-facing output must use the chosen language. '
            'Write only your assigned artifact; do not change state or call other agents.')


def expected_files(root=ROOT):
    catalog = json.loads((root / 'brainova/katalog.json').read_text(encoding='utf-8'))
    files = {}
    for role in catalog['roles']:
        name = role['name']
        desc = json.dumps(role.get('description_en', '') + ' / ' + role['description'], ensure_ascii=False)
        body = role_instructions(name)
        files[f'.claude/agents/{name}.md'] = (
            f'---\nname: {name}\ndescription: {desc}\ntools: {", ".join(role["claude_tools"])}\n'
            f'model: inherit\n---\n\n{MARKER}\n\n{body}\n')
        toml = (f'# Üretilmiştir: python scripts/build_adapters.py\n'
                f'name = {json.dumps(name)}\ndescription = {desc}\n'
                f'developer_instructions = {json.dumps(body, ensure_ascii=False)}\n')
        tomllib.loads(toml)
        files[f'.codex/agents/{name}.toml'] = toml
    for workflow in catalog['workflows']:
        name = workflow['name']
        for entry in (name, *workflow.get('aliases', [])):
            if f'.claude/commands/{entry}.md' in files:
                raise ValueError(f'Duplicate workflow entry: {entry}')
            desc = json.dumps(workflow.get('description_en', '') + ' / ' + workflow['description'], ensure_ascii=False)
            files[f'.claude/commands/{entry}.md'] = (
                f'---\ndescription: {desc}\nargument-hint: {json.dumps(workflow["arguments"])}\n---\n\n{MARKER}\n\n'
                f'Request: `{entry} $ARGUMENTS` (shared workflow: `{name}`). Read '
                '`brainova/language.md`, `brainova/kurallar.md` and `brainova/formatlar.md`, then '
                f'`brainova/akislar/{name}.md`. Use the saved workspace language; for a new '
                'workspace follow the user’s explicit preference or request language. '
                'An English command name alone does not change an existing workspace language. '
                'Parse arguments as user input; never interpolate them directly into shell code.\n')
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Dosya yazmadan eşitliği denetle.')
    args = parser.parse_args()
    files = expected_files()
    stale = []
    for rel, content in files.items():
        path = ROOT / rel
        if not path.exists() or path.read_text(encoding='utf-8') != content:
            stale.append(rel)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding='utf-8', newline='\n')
    # Old adapters must not silently survive a catalog rename/removal.
    for folder, pattern in (('.claude/agents', '*.md'), ('.claude/commands', '*.md'),
                            ('.codex/agents', '*.toml')):
        for path in (ROOT / folder).glob(pattern):
            if path.relative_to(ROOT).as_posix() not in files:
                stale.append(path.relative_to(ROOT).as_posix() + ' (katalog dışında; elle inceleyin)')
    if args.check and stale:
        print('Girişler güncel değil:\n' + '\n'.join(stale))
        return 1
    print(f'{len(files)} araç girişi ' + ('doğrulandı.' if args.check else 'üretildi.'))
    return 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
