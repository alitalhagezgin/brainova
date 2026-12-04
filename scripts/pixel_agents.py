"""Optional Pixel Agents 1.6.0 observer. Never launches models or an embedded terminal."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VERSION = '1.6.0'
HIDDEN = getattr(subprocess, 'CREATE_NO_WINDOW', 0)


def tool_directory():
    if os.name == 'nt':
        base = Path(os.environ.get('LOCALAPPDATA', Path.home() / 'AppData/Local'))
    else:
        base = Path(os.environ.get('XDG_DATA_HOME', Path.home() / '.local/share'))
    return base / 'Brainova/tools/pixel-agents' / VERSION


def installed_entry(directory):
    package = directory / 'node_modules/pixel-agents'
    manifest, entry = package / 'package.json', package / 'dist/cli.js'
    if not manifest.is_file() or not entry.is_file():
        return None
    data = json.loads(manifest.read_text(encoding='utf-8'))
    return entry if data.get('name') == 'pixel-agents' and data.get('version') == VERSION else None


def node_binary():
    executable = shutil.which('node')
    if not executable:
        raise ValueError('Node.js 20+ is required / Node.js 20+ gerekli.')
    probe = subprocess.run([executable, '--version'], text=True, capture_output=True,
                           encoding='utf-8', timeout=8, creationflags=HIDDEN)
    match = re.fullmatch(r'v(\d+)\.\d+\.\d+\s*', probe.stdout)
    if probe.returncode or not match or int(match[1]) < 20:
        raise ValueError('Node.js 20+ is required / Node.js 20+ gerekli.')
    return executable


def initialize_observer_settings(config):
    """Choose transcript-only, project-scoped defaults ONLY for a fresh Pixel install."""
    if config.exists():
        return False
    config.parent.mkdir(parents=True, exist_ok=True)
    initial = {'standalone': {'soundEnabled': False, 'alwaysShowLabels': True,
                             'watchAllSessions': False, 'bypassPermissions': False,
                             'showHostDirectories': True},
               'hooksEnabled': {'claude': False}}
    with config.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(initial, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    return True


def install(directory, config):
    node_binary()
    entry = installed_entry(directory)
    if entry is None:
        npm = shutil.which('npm.cmd' if os.name == 'nt' else 'npm')
        if not npm:
            raise ValueError('npm was not found / npm bulunamadı.')
        directory.mkdir(parents=True, exist_ok=True)
        subprocess.run([npm, 'install', '--prefix', str(directory), '--no-save', '--package-lock=false',
                        '--ignore-scripts', '--omit=dev', '--omit=optional', '--no-audit', '--no-fund',
                        f'pixel-agents@{VERSION}'], check=True, creationflags=HIDDEN)
        entry = installed_entry(directory)
        if entry is None:
            raise ValueError('The pinned Pixel Agents package is incomplete.')
    created = initialize_observer_settings(config)
    return {'version': VERSION, 'entry': str(entry), 'fresh_observer_settings': created}


def watch_command(directory, workspace, config, port=None):
    node = node_binary()
    workspace = workspace.resolve(strict=True)
    if not (workspace / 'AGENTS.md').is_file() or not (workspace / 'brainova/katalog.json').is_file():
        raise ValueError('--workspace must be a Brainova repository root / Brainova repo kökü gerekli.')
    entry = installed_entry(directory)
    if entry is None:
        raise ValueError('Run python scripts/pixel_agents.py install first / Önce install çalıştır.')
    # Respect existing preferences instead of silently replacing another Pixel setup.
    settings = json.loads(config.read_text(encoding='utf-8')) if config.is_file() else {}
    if settings.get('standalone', {}).get('watchAllSessions', False):
        raise ValueError('Turn off Watch All Sessions in Pixel Agents before using this project-scoped launcher.')
    if settings.get('hooksEnabled', {}).get('claude', True):
        raise ValueError('This observer uses transcript mode. Turn off Instant Detection (Hooks) in Pixel Agents first.')
    command = [node, str(entry), '--host', '127.0.0.1', '--no-terminal']
    if port is not None:
        if not 1 <= port <= 65535:
            raise ValueError('Port must be between 1 and 65535.')
        command += ['--port', str(port)]
    return command, workspace


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('install', help='Install the pinned observer under your user tools directory, outside the repo.')
    watch = sub.add_parser('watch', help='Observe Claude activity in one Brainova project; no embedded terminal/hooks.')
    watch.add_argument('--workspace', type=Path, default=ROOT)
    watch.add_argument('--port', type=int)
    args = parser.parse_args(argv)
    directory = tool_directory()
    config = Path.home() / '.pixel-agents/config.json'
    try:
        if args.command == 'install':
            result = install(directory, config)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            command, workspace = watch_command(directory, args.workspace, config, args.port)
            return subprocess.call(command, cwd=workspace, creationflags=HIDDEN)
        return 0
    except KeyboardInterrupt:
        return 130
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f'Pixel Agents: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    raise SystemExit(main())
