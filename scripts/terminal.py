"""Read-only discovery, environment checks and plain-text output. No model calls."""
from __future__ import annotations

from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys

if __package__:
    from .localization import pack, text
else:
    from localization import pack, text


def repository_problems(root):
    if __package__:
        from .check_repo import check
    else:
        from check_repo import check
    return check(root)


def probe_engine(name):
    executable = shutil.which(name)
    if not executable:
        return {'installed': False, 'usable': False, 'version': None, 'reason': 'not_found'}
    try:
        result = subprocess.run([executable, '--version'], capture_output=True, text=True,
                                encoding='utf-8', errors='replace', timeout=8,
                                creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        output = re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]', '', result.stdout).strip()
        version = output.splitlines()[0][:160] if output else None
        usable = result.returncode == 0 and bool(version)
        return {'installed': True, 'usable': usable, 'version': version,
                'reason': None if usable else 'version_failed'}
    except (OSError, subprocess.TimeoutExpired):
        return {'installed': True, 'usable': False, 'version': None, 'reason': 'version_failed'}


def doctor(root, engine='any', language='tr'):
    checks = [{'id': 'python', 'status': 'ok' if sys.version_info >= (3, 11) else 'error',
               'message': text(language, 'doctor_python', version=platform.python_version())}]
    try:
        problems = repository_problems(root)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        problems = [str(exc)]
    checks.append({'id': 'repository', 'status': 'error' if problems else 'ok',
                   'message': text(language, 'doctor_repo_bad' if problems else 'doctor_repo_ok'),
                   'details': problems[:5]})
    engines = {}
    for name in (('codex', 'claude') if engine == 'any' else (engine,)):
        probe = probe_engine(name)
        engines[name] = probe
        checks.append({'id': name,
                       'status': 'ok' if probe['usable'] else 'warning' if engine == 'any' else 'error',
                       'message': name + ': ' + (probe['version'] if probe['usable'] else
                           text(language, 'doctor_' + probe['reason']))})
    available = any(item['usable'] for item in engines.values())
    if not available:
        checks.append({'id': 'engine', 'status': 'error', 'message': text(language, 'doctor_engine_required')})
    ok = available and all(item['status'] != 'error' for item in checks)
    return {'command': 'doctor', 'language': language, 'ok': ok, 'checks': checks,
            'engines': engines, 'notes': [text(language, 'doctor_scope'), text(language, 'doctor_one_engine')]}


def list_workspaces(root, inspect, validate, language='tr'):
    """Never migrate state; ignore the shared template and refuse linked directories."""
    base = (Path(root) / 'yarismalar').resolve()
    result = {'command': 'list', 'language': language, 'ok': True, 'workspaces': [], 'issues': []}
    if not base.exists():
        return result
    for path in sorted(base.iterdir(), key=lambda p: p.name):
        if path.name.startswith(('_', '.')) or not path.is_dir():
            continue
        if path.is_symlink() or path.resolve() != base / path.name:
            result['issues'].append({'slug': path.name, 'reason': text(language, 'terminal_link_skipped')})
            continue
        try:
            validate(root, path.name, language)
            result['workspaces'].append(inspect(path))
        except (ValueError, OSError, KeyError, TypeError, AttributeError):
            result['issues'].append({'slug': path.name, 'reason': text(language, 'terminal_record_unreadable')})
    result['ok'] = not result['issues']
    return result


def next_step(status, language):
    if status.get('legacy'):
        return text(language, 'legacy_next')
    if status.get('active_round'):
        active = status['active_round']
        return text(language, active['stage'], roles=', '.join(active['pending_roles']))
    key = ('approve_next' if not status['brief_approved'] else
           'card_next' if status['latest_card'] else 'idea_next')
    return text(language, key)


def render_status(status, language):
    def t(key, **values):
        return text(language, key, **values)
    lines = [f'Brainova | {t("status_title")}: {status["slug"]}', '']
    if status.get('legacy'):
        lines += [t('terminal_legacy'), f'{t("latest_card")}: {status.get("latest_card") or t("none")}']
    else:
        route = t('route_' + status['route']) if status['route'] else t('not_selected')
        lines += [f'{t("language")}: {pack(status["language"])["name"]}',
                  f'{t("route")}: {route}',
                  f'{t("terminal_sources")}: {len(status["source_files"])}',
                  f'{t("brief_approval")}: {t("current") if status["brief_approved"] else t("not_current")}',
                  f'{t("latest_card")}: {status["latest_card"] or t("none")}',
                  f'{t("terminal_completed_rounds")}: {status["completed_rounds"]}']
        active = status['active_round']
        if active:
            pending = active['pending_roles']
            lines += ['', f'{t("round")} {active["id"]}: {active["input"]} -> {active["output"]}',
                      t('terminal_progress', completed=len(active['roles']) - len(pending), total=len(active['roles']))]
            for role in active['roles']:
                label = t('terminal_role_pending' if role in pending else 'terminal_role_ready')
                lines.append(f'  [{label}] {role}')
        else:
            lines += ['', t('no_open_round')]
        if status.get('presentation'):
            lines += ['', t('terminal_presentation') + ':']
            for filename, freshness in status['presentation'].items():
                lines.append(f'  [{t("terminal_" + freshness)}] {filename}')
    lines += ['', t('next_step') + ':', '  ' + next_step(status, language)]
    return '\n'.join(lines)


def render_result(result, language):
    def t(key, **values):
        return text(language, key, **values)
    if result.get('command') == 'doctor':
        lines = ['Brainova | ' + t('doctor_title'), '']
        for item in result['checks']:
            lines.append(f'[{t("terminal_check_" + item["status"])}] {item["message"]}')
            lines += ['  ' + detail for detail in item.get('details', [])]
        lines += ['', t('doctor_ready' if result['ok'] else 'doctor_not_ready')]
        lines += ['', *result['notes']]
        return '\n'.join(lines)
    if result.get('command') == 'list':
        lines = ['Brainova | ' + t('terminal_workspaces'), '']
        if not result['workspaces']:
            lines.append(t('terminal_no_workspaces'))
        for status in result['workspaces']:
            label = t('terminal_legacy') if status['legacy'] else pack(status['language'])['name']
            lines += [f'{status["slug"]} | {label}', '  ' + next_step(status, language), '']
        for issue in result['issues']:
            lines.append(f'[{t("terminal_check_warning")}] {issue["slug"]}: {issue["reason"]}')
        return '\n'.join(lines).rstrip()
    return render_status(result, language)
