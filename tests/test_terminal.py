"""Terminal behavior, using only temporary workspaces and mocked CLI version calls."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts import brainova as b
from scripts import terminal

ROOT = Path(__file__).resolve().parents[1]


class TerminalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / 'yarismalar/_sablon', self.root / 'yarismalar/_sablon')
        shutil.copytree(ROOT / 'brainova/sablonlar/en', self.root / 'brainova/sablonlar/en')
        b.initialize(self.root, 'demo')
        self.path = self.root / 'yarismalar/demo'

    def call(self, *args, default_format='text'):
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = b.cli(['--root', str(self.root), *args], default_format=default_format)
        return code, stdout.getvalue(), stderr.getvalue()

    def snapshot(self):
        return {str(p.relative_to(self.root)): p.read_bytes()
                for p in self.root.rglob('*') if p.is_file()}

    def ready(self):
        for name, content in [('01-brief.md', '# Fictional brief'),
                              ('01-rubrik.md', '# Fictional rubric'),
                              ('05-secim.md', '# U-01\nThe user’s small physical trial.')]:
            (self.path / name).write_text(content, encoding='utf-8')
        b.main(['--root', str(self.root), 'approve-brief', 'demo'])

    def report(self, role):
        active = b.load(self.path)['active_round']
        (self.path / '06-degerlendirme' / f'{role}.md').write_text(
            f'**Input:** {active["input"]}\n**Input SHA256:** {active["input_sha256"]}\n'
            f'**Round:** {active["id"]}\n**Date:** 2030-01-01\n'
            '**Verdict:** conditional\n**Score:** 7/10\n\n## Decision\nFictional review.', encoding='utf-8')

    def test_root_launcher_defaults_to_text_and_helper_keeps_json(self):
        for script, machine in [('brainova.py', False), ('scripts/brainova.py', True)]:
            result = subprocess.run([sys.executable, '-B', str(ROOT / script), '--root', str(self.root),
                                     'status', 'demo'], text=True, capture_output=True, encoding='utf-8')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, '')
            if machine:
                self.assertEqual(json.loads(result.stdout), b.inspect(self.path))
            else:
                self.assertIn('Brainova | Durum: demo', result.stdout)

    def test_json_and_language_options_work_before_or_after_command(self):
        expected = b.inspect(self.path)
        for args in [('--json', 'status', 'demo'), ('status', 'demo', '--json'),
                     ('--language', 'en', 'status', 'demo', '--json')]:
            code, out, err = self.call(*args)
            self.assertEqual((code, err), (0, ''))
            self.assertEqual(json.loads(out), expected)
        code, out, _ = self.call('status', 'demo', '--language', 'en')
        self.assertEqual(code, 0)
        self.assertIn('Brainova | Status: demo', out)
        self.assertIn('Complete the brief/rubric', out)

    def test_root_without_arguments_shows_help_successfully(self):
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'brainova.py')],
                                text=True, capture_output=True, encoding='utf-8')
        self.assertEqual((result.returncode, result.stderr), (0, ''))
        self.assertIn('doctor', result.stdout)
        self.assertIn('list', result.stdout)

    def test_text_status_does_not_write_or_approve(self):
        before = self.snapshot()
        code, out, _ = self.call('status', 'demo')
        self.assertEqual(code, 0)
        self.assertIn('Brief onayı: yok veya eski', out)
        self.assertIn('Sıradaki adım:', out)
        self.assertEqual(before, self.snapshot())

    def test_human_progress_tracks_only_missing_roles_and_then_moderator(self):
        self.ready()
        b.start_round(self.path, ['cto', 'hedef-kullanici'])
        self.report('cto')
        _, out, _ = self.call('status', 'demo')
        self.assertIn('Seçili raporlar: 1/2 hazır', out)
        self.assertIn('[hazır] cto', out)
        self.assertIn('[bekliyor] hedef-kullanici', out)
        self.report('hedef-kullanici')
        _, out, _ = self.call('status', 'demo', '--language', 'en')
        self.assertIn('Selected reports: 2/2 ready', out)
        self.assertIn('run only the moderator', out)

    def test_context_changes_and_outdated_presentations_remain_visible(self):
        self.ready()
        b.start_round(self.path, ['cto'])
        (self.path / '01-rubrik.md').write_text('# Changed context', encoding='utf-8')
        (self.path / '08-sunum/sunum-plani.md').write_text('# Old unbound presentation', encoding='utf-8')
        _, out, _ = self.call('status', 'demo', '--language', 'en')
        self.assertIn('brief/rubric changed during the round', out)
        self.assertIn('[outdated] sunum-plani.md', out)

    def test_list_excludes_templates_and_does_not_create_missing_base(self):
        code, out, _ = self.call('list', '--json')
        self.assertEqual(code, 0)
        self.assertEqual([w['slug'] for w in json.loads(out)['workspaces']], ['demo'])
        absent = self.root / 'no-repo'
        result = b.main(['--root', str(absent), 'list'])
        self.assertEqual(result['workspaces'], [])
        self.assertFalse(absent.exists())

    def test_list_keeps_legacy_and_broken_records_read_only(self):
        legacy = self.root / 'yarismalar/legacy'
        legacy.mkdir()
        (legacy / '05-secim.md').write_text('# Historical fictional card', encoding='utf-8')
        broken = self.root / 'yarismalar/broken'
        broken.mkdir()
        (broken / 'durum.json').write_text('{broken', encoding='utf-8')
        before = self.snapshot()
        code, out, err = self.call('list', '--json')
        result = json.loads(out)
        self.assertEqual((code, err), (1, ''))
        self.assertEqual([w['slug'] for w in result['workspaces']], ['demo', 'legacy'])
        self.assertTrue(result['workspaces'][1]['legacy'])
        self.assertEqual(result['issues'][0]['slug'], 'broken')
        self.assertEqual(before, self.snapshot())

    def test_list_refuses_linked_directories_without_inspecting_them(self):
        outside = self.root / 'outside'
        outside.mkdir()
        link = self.root / 'yarismalar/linked'
        try:
            link.symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest('Symlinks unavailable in this environment.')
        visited = []
        def inspect(path):
            visited.append(path)
            return b.inspect(path)
        result = terminal.list_workspaces(self.root, inspect, b.workspace)
        self.assertNotIn(link, visited)
        self.assertEqual(result['issues'][0]['slug'], 'linked')

    def test_language_command_changes_workspace_but_display_override_does_not(self):
        before = self.snapshot()
        self.call('status', 'demo', '--language', 'en')
        self.assertEqual(before, self.snapshot())
        code, out, _ = self.call('language', 'demo', 'en')
        self.assertEqual(code, 0)
        self.assertIn('Output language: English', out)
        self.assertEqual(b.load(self.path)['language'], 'en')

    def test_new_english_workspace_uses_same_initialization_contract(self):
        code, out, _ = self.call('init', 'english-demo', '--language', 'en', '--json')
        result = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(result['language'], 'en')
        self.assertFalse(result['brief_approved'])
        self.assertIsNone(result['latest_card'])
        self.assertFalse((self.root / 'yarismalar/english-demo/05-secim.md').exists())

    def test_fatal_json_errors_have_nonzero_exit_and_no_success_output(self):
        code, out, err = self.call('status', '../outside', '--json')
        self.assertEqual(code, 1)
        self.assertEqual(out, '')
        self.assertIn('error', json.loads(err))

    def test_structurally_invalid_state_fails_without_repair_or_traceback(self):
        for bad in ([], {'schema_version':1}, {**b.load(self.path), 'rounds':{}}):
            raw = json.dumps(bad)
            (self.path / 'durum.json').write_text(raw, encoding='utf-8')
            code, out, err = self.call('status', 'demo', '--json')
            self.assertEqual((code, out), (1, ''))
            self.assertIn('durum.json', json.loads(err)['error'])
            self.assertEqual((self.path / 'durum.json').read_text(encoding='utf-8'), raw)

    def test_display_language_also_localizes_workspace_errors(self):
        before = self.snapshot()
        code, out, err = self.call('status', 'missing-demo', '--language', 'en', '--json')
        self.assertEqual((code, out), (1, ''))
        self.assertEqual(json.loads(err)['error'], 'Competition not found.')
        self.assertEqual(before, self.snapshot())

    def test_doctor_any_accepts_one_cli_and_does_not_call_models(self):
        before = self.snapshot()
        def which(name):
            return 'codex-test' if name == 'codex' else None
        with patch.object(terminal, 'repository_problems', return_value=[]), \
                patch.object(terminal.shutil, 'which', side_effect=which), \
                patch.object(terminal.subprocess, 'run', return_value=subprocess.CompletedProcess(
                    ['codex-test', '--version'], 0, 'codex-cli test-version\n', '')) as run:
            result = terminal.doctor(self.root, language='en')
        self.assertTrue(result['ok'])
        self.assertEqual(run.call_args.args[0], ['codex-test', '--version'])
        self.assertEqual(run.call_count, 1)
        self.assertIn('does not verify login', result['notes'][0])
        self.assertEqual(before, self.snapshot())

    def test_doctor_selected_engine_is_required_even_if_another_exists(self):
        with patch.object(terminal, 'repository_problems', return_value=[]), \
                patch.object(terminal.shutil, 'which', return_value=None):
            result = terminal.doctor(self.root, engine='codex')
        self.assertFalse(result['ok'])
        self.assertEqual(set(result['engines']), {'codex'})
        self.assertEqual(result['checks'][2]['status'], 'error')

    def test_doctor_fails_on_repo_mismatch_or_version_timeout(self):
        with patch.object(terminal, 'repository_problems', return_value=['stale adapter']), \
                patch.object(terminal, 'probe_engine', return_value={'installed':True, 'usable':True,
                                                                    'version':'test', 'reason':None}):
            self.assertFalse(terminal.doctor(self.root)['ok'])
        with patch.object(terminal.shutil, 'which', return_value='codex-test'), \
                patch.object(terminal.subprocess, 'run', side_effect=subprocess.TimeoutExpired('codex-test', 8)):
            self.assertEqual(terminal.probe_engine('codex')['reason'], 'version_failed')

    def test_doctor_json_exit_code_distinguishes_unavailable_environment(self):
        with patch.object(terminal, 'repository_problems', return_value=[]), \
                patch.object(terminal.shutil, 'which', return_value=None):
            code, out, err = self.call('doctor', '--json', '--language', 'en')
        self.assertEqual((code, err), (1, ''))
        self.assertFalse(json.loads(out)['ok'])


if __name__ == '__main__':
    unittest.main()
