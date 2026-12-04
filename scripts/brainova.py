"""Brainova workspaces and resumable rounds. Python 3.11+, standard library only."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

if __package__:
    from .localization import WorkspaceError, normalize, pack, text
else:
    from localization import WorkspaceError, normalize, pack, text

ROOT = Path(__file__).resolve().parents[1]
REVIEWERS = ('juri-uyesi', 'hedef-kullanici', 'yatirimci', 'cto',
             'rakip-arastirmaci', 'seytanin-avukati', 'regulasyon-etik')
RESERVED = {'con', 'prn', 'aux', 'nul', *(f'com{i}' for i in range(1, 10)),
            *(f'lpt{i}' for i in range(1, 10))}
ROUTES = {'kesif': 'kesif', 'discover': 'kesif', 'fikrim-var': 'fikrim-var',
          'existing-idea': 'fikrim-var', 'sunum': 'sunum', 'presentation': 'sunum'}
METADATA_ALIASES = {
    'Değerlendirilen sürüm': ('Input',), 'Girdi': ('Input',),
    'Girdi SHA256': ('Input SHA256',), 'Tur': ('Round',), 'Tarih': ('Date',),
    'Dayandığı kart': ('Source card',),
}


def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def workspace(root, slug, language='tr'):
    if (not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug)
            or len(slug) > 64 or slug in RESERVED):
        raise WorkspaceError('invalid_slug', language)
    base = (Path(root) / 'yarismalar').resolve()
    path = base / slug
    if path.resolve().parent != base:
        raise WorkspaceError('outside_workspace', language)
    return path


def filled(path):
    if not path.is_file() or path.name == '.gitkeep':
        return False
    if path.suffix.lower() != '.md':
        return path.stat().st_size > 0
    content = path.read_text(encoding='utf-8-sig')
    if re.search(r'DURUM:\s*ŞABLON|BRAINOVA_TEMPLATE', content, re.I):
        return False
    content = re.sub(r'<!--.*?-->', '', content, flags=re.S).strip()
    return bool(content)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def brief_digest(path):
    files = [path / '01-brief.md', path / '01-rubrik.md']
    if not all(filled(p) for p in files):
        return None
    return hashlib.sha256(''.join(digest(p) for p in files).encode()).hexdigest()


def metadata(path, key):
    if not filled(path):
        return None
    keys = (*METADATA_ALIASES.get(key, ()), key)
    pattern = r'^\*\*(?:' + '|'.join(re.escape(k) for k in keys) + r'):\*\*[^\S\n]*(.+?)\s*$'
    values = re.findall(pattern, path.read_text(encoding='utf-8-sig'), re.M)
    # A bilingual header is acceptable only when both spellings agree.
    return values[0] if values and len(set(values)) == 1 else None


def latest_card(path, state=None):
    if state is None and (path / 'durum.json').is_file():
        state = load(path)
    if state is not None:
        # Only completed descendants of the user's current selection are current.
        # A reselection must not silently send the old synthesis to the next reviewer.
        card = '05-secim.md' if filled(path / '05-secim.md') else None
        for previous in state['rounds']:
            output = path / previous['output']
            if (card == previous['input'] and digest(path / card) == previous['input_sha256']
                    and filled(output)):
                card = previous['output']
        return card
    candidates = []
    for p in path.glob('07-sentez-v*.md'):
        m = re.fullmatch(r'07-sentez-v(\d+)\.md', p.name)
        if m and filled(p):
            candidates.append((int(m[1]), p.name))
    if candidates:
        return max(candidates)[1]
    return '05-secim.md' if filled(path / '05-secim.md') else None


def load(path):
    p = path / 'durum.json'
    if not p.is_file():
        raise WorkspaceError('missing_state')
    state = json.loads(p.read_text(encoding='utf-8-sig'))
    if not isinstance(state, dict):
        raise WorkspaceError('invalid_state_record')
    if state.get('schema_version') != 1:
        raise WorkspaceError('unsupported_schema', state.get('language', 'tr'))
    required = {'slug', 'route', 'brief_approval', 'active_round', 'rounds', 'decisions'}
    if (not required <= state.keys() or not isinstance(state['rounds'], list)
            or not isinstance(state['decisions'], list)
            or state['active_round'] is not None and not isinstance(state['active_round'], dict)):
        raise WorkspaceError('invalid_state_record', state.get('language', 'tr'))
    return state


def valid_report(path, role, active):
    p = path / '06-degerlendirme' / f'{role}.md'
    if not filled(p):
        return False
    content = p.read_text(encoding='utf-8-sig')
    if re.search(r'^\*\*(Verdict|Score):\*\*', content, re.M):
        verdict = metadata(p, 'Verdict') in ('strong', 'conditional', 'weak')
        score = re.fullmatch(r'(\d+(?:[.,]\d+)?)\s*/\s*10', metadata(p, 'Score') or '')
    else:
        # Read old TR reports and early EN reports without rewriting their content or hashes.
        verdict = re.search(r'^## (?:Karar|Decision)\s*\n\s*(?:\*\*)?(Güçlü|Şartlı|Zayıf|Strong|Conditional|Weak)\b', content, re.M | re.I)
        score = re.search(r'^## (?:Puan|Score)\s*\n\s*(?:\*\*)?(\d+(?:[.,]\d+)?)\s*/\s*10', content, re.M)
    return (metadata(p, 'Değerlendirilen sürüm') == active['input']
            and metadata(p, 'Girdi SHA256') == active['input_sha256']
            and metadata(p, 'Tur') == str(active['id'])
            and bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}', metadata(p, 'Tarih') or ''))
            and bool(verdict) and bool(score) and 0 <= float(score[1].replace(',', '.')) <= 10)


def inspect(path, state=None):
    if not path.is_dir():
        raise WorkspaceError('missing_workspace')
    if state is None and not (path / 'durum.json').is_file():
        return {'slug': path.name, 'legacy': True, 'language': 'tr', 'latest_card': latest_card(path),
                'next': text('tr', 'legacy_next')}
    state = state or load(path)
    language = state.get('language', 'tr')
    current_brief = brief_digest(path)
    result = {'slug': path.name, 'legacy': False, 'route': state['route'], 'language': language,
              'brief_approved': bool(current_brief and current_brief == state['brief_approval']),
              'source_files': sorted(str(p.relative_to(path)) for p in (path / '00-kaynak').rglob('*')
                                     if filled(p)),
              'latest_card': latest_card(path, state), 'active_round': None,
              'completed_rounds': len(state['rounds'])}
    active = state['active_round']
    if active:
        inp = path / active['input']
        pending = [r for r in active['roles'] if not valid_report(path, r, active)]
        if current_brief != active['brief_sha256']:
            stage = 'context_changed'
        elif not filled(inp) or digest(inp) != active['input_sha256']:
            stage = 'input_changed'
        elif filled(path / active['output']):
            stage = 'archive_pending'
        elif pending:
            stage = 'reviews_pending'
        else:
            stage = 'moderator_pending'
        result['active_round'] = {**active, 'stage': stage, 'pending_roles': pending}
        result['next'] = text(language, stage, roles=', '.join(pending))
    elif not result['brief_approved']:
        result['next'] = text(language, 'approve_next')
    elif result['latest_card']:
        result['next'] = text(language, 'card_next')
    else:
        result['next'] = text(language, 'idea_next')
    card = result['latest_card']
    result['presentation'] = {}
    for name in ('sunum-plani.md', 'soru-cevap.md'):
        p = path / '08-sunum' / name
        result['presentation'][name] = ('missing' if not filled(p) else
            'current' if card and metadata(p, 'Dayandığı kart') == card
            and metadata(p, 'Girdi SHA256') == digest(path / card) else 'stale')
    return result


def render(path, state):
    status = inspect(path, state)
    language = state.get('language', 'tr')
    def t(key):
        return text(language, key)
    lines = [f'# {t("status_title")}: {path.name}', '', f'<!-- {t("generated_notice")} -->',
             '', f'- **{t("language")}:** {pack(language)["name"]} ({language})',
             f'- **{t("route")}:** {state["route"] or t("not_selected")}',
             f'- **{t("brief_approval")}:** {t("current") if status["brief_approved"] else t("not_current")}',
             f'- **{t("latest_card")}:** {status["latest_card"] or t("none")}',
             f'- **{t("next_step")}:** {status["next"]}', '', f'## {t("active_round")}', '']
    if status['active_round']:
        a = status['active_round']
        lines += [f'- **{t("round")}:** {a["id"]}', f'- **{t("input")}:** {a["input"]}',
                  f'- **{t("input_hash")}:** {a["input_sha256"]}', f'- **{t("output")}:** {a["output"]}',
                  f'- **{t("stage")}:** {a["stage"]}', '', f'| {t("role")} | {t("report")} |', '|---|---|']
        lines += [f'| {r} | {t("pending") if r in a["pending_roles"] else t("current")} |' for r in a['roles']]
    else:
        lines += [t('no_open_round')]
    lines += ['', f'## {t("round_history")}', '', f'| {t("round")} | {t("input")} | {t("synthesis")} | {t("archive")} |', '|---|---|---|---|']
    lines += [f'| {a["id"]} | {a["input"]} | {a["output"]} | {a["archive"]} |' for a in state['rounds']]
    lines += ['', f'## {t("decisions")}', '']
    lines += [f'- {d["at"]}: {d["text"].replace(chr(10), " ")}' for d in state['decisions']]
    return '\n'.join(lines) + '\n'


def atomic_write(path, content):
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(content, encoding='utf-8', newline='\n')
    tmp.replace(path)


def save(path, state):
    atomic_write(path / 'durum.json', json.dumps(state, ensure_ascii=False, indent=2) + '\n')
    atomic_write(path / 'durum.md', render(path, state))


def decision(state, text):
    state['decisions'].append({'at': now(), 'text': text})


def initialize(root, slug, language='tr'):
    language = normalize(language)
    path = workspace(root, slug, language)
    if path.exists():
        raise WorkspaceError('already_exists', language)
    template_dir = Path(root) / ('yarismalar/_sablon' if language == 'tr' else f'brainova/sablonlar/{language}')
    templates = {name: (template_dir / name).read_text(encoding='utf-8-sig')
                 for name in ('00-yonelim.md', '00-ekip.md')}
    path.mkdir(parents=True)
    for folder in ('00-kaynak', '02-fikirler', '06-degerlendirme', '08-sunum'):
        (path / folder).mkdir()
    for name, content in templates.items():
        (path / name).write_text(content.replace('<slug>', slug), encoding='utf-8', newline='\n')
    state = {'schema_version': 1, 'slug': slug, 'language': language, 'route': None, 'brief_approval': None,
             'active_round': None, 'rounds': [], 'decisions': []}
    save(path, state)
    return inspect(path)


def start_round(path, roles=None):
    state = load(path)
    language = state.get('language', 'tr')
    if not inspect(path, state)['brief_approved']:
        raise WorkspaceError('approval_required', language)
    if state['active_round']:
        if roles is not None and roles != state['active_round']['roles']:
            raise WorkspaceError('roles_locked', language)
        return inspect(path, state)
    roles = list(REVIEWERS) if roles is None else roles
    if not roles or len(set(roles)) != len(roles) or any(r not in REVIEWERS for r in roles):
        raise WorkspaceError('invalid_roles', language)
    card = latest_card(path)
    if not card:
        raise WorkspaceError('missing_card', language)
    numbers = [int(m[1]) for p in path.glob('07-sentez-v*.md')
               if (m := re.fullmatch(r'07-sentez-v(\d+)\.md', p.name)) and filled(p)]
    target = f'07-sentez-v{max(numbers, default=0) + 1}.md'
    used = [a['id'] for a in state['rounds']]
    used += [int(p.name.split('-')[1]) for p in (path / '06-degerlendirme/arsiv').glob('tur-*')
             if re.fullmatch(r'tur-\d+', p.name)]
    active = {'id': max(used, default=0) + 1, 'input': card, 'input_sha256': digest(path / card),
              'brief_sha256': brief_digest(path),
              'output': target, 'roles': roles, 'started_at': now()}
    state['active_round'] = active
    decision(state, text(language, 'review_scope', roles=', '.join(roles)))
    save(path, state)
    return inspect(path, state)


def close_round(path):
    state = load(path)
    language = state.get('language', 'tr')
    active = state['active_round']
    if not active:
        return inspect(path, state)  # Repeating a successful close is harmless.
    status = inspect(path, state)['active_round']
    if status['stage'] != 'archive_pending' or status['pending_roles']:
        raise WorkspaceError('incomplete_round', language)
    output = path / active['output']
    if (metadata(output, 'Tur') != str(active['id']) or metadata(output, 'Girdi') != active['input']
            or metadata(output, 'Girdi SHA256') != active['input_sha256']):
        raise WorkspaceError('synthesis_mismatch', language)
    archive = path / '06-degerlendirme' / 'arsiv' / f'tur-{active["id"]}'
    archive.mkdir(parents=True, exist_ok=True)
    files = [p for r in REVIEWERS if filled(p := path / '06-degerlendirme' / f'{r}.md')]
    files += [path / active['input'], output]
    # Validate every existing copy before writing anything; interrupted archiving can resume.
    for source in files:
        dest = archive / source.name
        if dest.exists() and digest(dest) != digest(source):
            raise WorkspaceError('archive_collision', language, name=dest.name)
    for source in files:
        dest = archive / source.name
        if not dest.exists():
            atomic_write_bytes(dest, source.read_bytes())
    manifest = {**active, 'output_sha256': digest(output),
                'files': {p.name: digest(p) for p in files}}
    manifest_path = archive / '_tur.json'
    if manifest_path.exists() and json.loads(manifest_path.read_text(encoding='utf-8')) != manifest:
        raise WorkspaceError('manifest_collision', language)
    atomic_write(manifest_path, json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    state['rounds'].append({**active, 'output_sha256': digest(output),
                            'archive': str(archive.relative_to(path)).replace('\\', '/'),
                            'closed_at': now()})
    state['active_round'] = None
    save(path, state)
    return inspect(path, state)


def atomic_write_bytes(path, content):
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_bytes(content)
    tmp.replace(path)


def cancel_round(path, reason):
    state = load(path)
    language = state.get('language', 'tr')
    active = state['active_round']
    if not active:
        raise WorkspaceError('no_active_round', language)
    archive = path / '06-degerlendirme' / 'arsiv' / f'tur-{active["id"]}'
    if archive.exists():
        raise WorkspaceError('cancel_archive_exists', language)
    archive.mkdir(parents=True)
    for role in REVIEWERS:
        source = path / '06-degerlendirme' / f'{role}.md'
        if filled(source):
            atomic_write_bytes(archive / source.name, source.read_bytes())
    atomic_write(archive / '_iptal.json', json.dumps({**active, 'reason': reason}, ensure_ascii=False, indent=2))
    decision(state, text(language, 'round_cancelled', round=active['id'], reason=reason))
    state['active_round'] = None
    save(path, state)
    return inspect(path, state)


def set_language(path, language):
    language = normalize(language)
    state = load(path)
    state['language'] = language
    direction = path / '00-yonelim.md'
    if direction.is_file():
        content = direction.read_text(encoding='utf-8-sig')
        line = f'- **{text(language, "language")}:** {pack(language)["name"]} ({language})'
        pattern = r'^- \*\*(?:Çıktı dili|Output language):\*\*.*$'
        if re.search(pattern, content, re.M):
            content = re.sub(pattern, lambda _: line, content, count=1, flags=re.M)
        else:
            content = content.rstrip() + '\n\n' + line + '\n'
        atomic_write(direction, content)
    decision(state, text(language, 'language_selected', name=pack(language)['name']))
    save(path, state)
    return inspect(path, state)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    def options(target, suppress=False):
        default = argparse.SUPPRESS if suppress else None
        target.add_argument('--root', type=Path, default=argparse.SUPPRESS if suppress else ROOT,
                            help='Repository root; defaults to this checkout.')
        target.add_argument('--language', default=default, help='Display language: tr or en; init also sets workspace language.')
        output = target.add_mutually_exclusive_group()
        output.add_argument('--json', dest='output_format', action='store_const', const='json', default=default,
                            help='Machine-readable JSON; no terminal decoration.')
        output.add_argument('--text', dest='output_format', action='store_const', const='text', default=default,
                            help='Readable terminal summary.')
    options(parser)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('init', 'status', 'refresh', 'approve-brief', 'start-round', 'close-round',
                 'cancel-round', 'route', 'decide', 'language', 'list', 'doctor'):
        cmd = sub.add_parser(name)
        options(cmd, suppress=True)
        if name not in ('list', 'doctor'):
            cmd.add_argument('slug')
        if name == 'doctor':
            cmd.add_argument('--engine', choices=('any', 'codex', 'claude'), default='any',
                             help='Check one chosen CLI, or accept either CLI (default: any).')
        if name == 'language':
            cmd.add_argument('new_language', help='Workspace output language: tr or en.')
        if name == 'start-round':
            cmd.add_argument('--roles', help='Comma-separated reviewer IDs; defaults to all seven.')
        if name == 'route':
            cmd.add_argument('route', choices=tuple(ROUTES))
        if name in ('decide', 'cancel-round'):
            cmd.add_argument('text')
    return parser.parse_args(argv)


def execute(args):
    language = normalize(args.language or 'tr')
    if args.command in ('list', 'doctor'):
        if __package__:
            from .terminal import doctor, list_workspaces
        else:
            from terminal import doctor, list_workspaces
        if args.command == 'doctor':
            return doctor(args.root, args.engine, language)
        return list_workspaces(args.root, inspect, workspace, language)
    path = workspace(args.root, args.slug, language)
    if args.command == 'init':
        return initialize(args.root, args.slug, language)
    if args.command == 'language':
        return set_language(path, args.new_language)
    if args.command == 'status':
        return inspect(path)
    if args.command == 'start-round':
        return start_round(path, args.roles.split(',') if args.roles is not None else None)
    if args.command == 'close-round':
        return close_round(path)
    if args.command == 'cancel-round':
        return cancel_round(path, args.text)
    state = load(path)
    language = state.get('language', 'tr')
    if args.command == 'approve-brief':
        value = brief_digest(path)
        if not value:
            raise WorkspaceError('brief_incomplete', language)
        state['brief_approval'] = value
        decision(state, text(language, 'brief_approved'))
    elif args.command == 'route':
        state['route'] = ROUTES[args.route]
        decision(state, text(language, 'route_selected', route=state['route']))
    elif args.command == 'decide':
        decision(state, args.text)
    save(path, state)
    return inspect(path, state)


def main(argv=None):
    return execute(parse_args(argv))


def cli(argv=None, default_format='json'):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    args = parse_args(argv)
    try:
        result = execute(args)
        output_format = args.output_format or default_format
        if output_format == 'json':
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            if __package__:
                from .terminal import render_result
            else:
                from terminal import render_result
            print(render_result(result, normalize(args.language or result.get('language', 'tr'))))
        return 0 if result.get('ok', True) else 1
    except (ValueError, OSError, KeyError, TypeError) as exc:
        language = exc.language if isinstance(exc, WorkspaceError) else 'tr'
        if args.language:
            try:
                language = normalize(args.language)
            except ValueError:
                pass
        message = text(language, exc.key, **exc.values) if isinstance(exc, WorkspaceError) else str(exc)
        prefix = text(language, 'error') if isinstance(exc, WorkspaceError) else 'Error / Hata'
        if args.output_format == 'json' or (not args.output_format and default_format == 'json'):
            print(json.dumps({'error': message}, ensure_ascii=False), file=sys.stderr)
        else:
            print(f'{prefix}: {message}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(cli())
