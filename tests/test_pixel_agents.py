"""Optional observer boundaries. No npm, model call or real user config is used."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import pixel_agents as pixel


class PixelObserverTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.tools = self.base / 'tools'
        self.config = self.base / 'pixel/config.json'
        self.workspace = self.base / 'repo with spaces'
        (self.workspace / 'brainova').mkdir(parents=True)
        (self.workspace / 'brainova/katalog.json').write_text('{}', encoding='utf-8')
        (self.workspace / 'AGENTS.md').write_text('Fictional test repository.', encoding='utf-8')

    def fake_install(self, version=pixel.VERSION):
        package = self.tools / 'node_modules/pixel-agents'
        (package / 'dist').mkdir(parents=True, exist_ok=True)
        (package / 'dist/cli.js').write_text('// Not executed.', encoding='utf-8')
        (package / 'package.json').write_text(json.dumps({'name':'pixel-agents','version':version}), encoding='utf-8')

    def test_fresh_defaults_do_not_touch_or_replace_existing_settings(self):
        self.assertTrue(pixel.initialize_observer_settings(self.config))
        data = json.loads(self.config.read_text(encoding='utf-8'))
        self.assertFalse(data['hooksEnabled']['claude'])
        self.assertFalse(data['standalone']['watchAllSessions'])
        original = b'{"standalone":{"soundEnabled":true},"custom":"preserve"}'
        self.config.write_bytes(original)
        self.assertFalse(pixel.initialize_observer_settings(self.config))
        self.assertEqual(self.config.read_bytes(), original)

    def test_watch_is_local_project_scoped_and_embedded_terminal_is_disabled(self):
        self.fake_install()
        pixel.initialize_observer_settings(self.config)
        before = self.config.read_bytes()
        with patch.object(pixel, 'node_binary', return_value='node-test'):
            command, cwd = pixel.watch_command(self.tools, self.workspace, self.config, 3100)
        self.assertEqual(command[-5:], ['--host','127.0.0.1','--no-terminal','--port','3100'])
        self.assertEqual(cwd, self.workspace.resolve())
        self.assertEqual(self.config.read_bytes(), before)

    def test_existing_hooks_or_global_scan_require_explicit_preference_change(self):
        self.fake_install()
        self.config.parent.mkdir()
        for data in ({'hooksEnabled':{'claude':True}},
                     {'hooksEnabled':{'claude':False},'standalone':{'watchAllSessions':True}}):
            self.config.write_text(json.dumps(data), encoding='utf-8')
            before = self.config.read_bytes()
            with patch.object(pixel, 'node_binary', return_value='node-test'), self.assertRaises(ValueError):
                pixel.watch_command(self.tools, self.workspace, self.config)
            self.assertEqual(before, self.config.read_bytes())

    def test_missing_or_wrong_package_never_triggers_implicit_install(self):
        pixel.initialize_observer_settings(self.config)
        with patch.object(pixel, 'node_binary', return_value='node-test'), \
                patch.object(pixel.subprocess, 'run') as run:
            with self.assertRaises(ValueError):
                pixel.watch_command(self.tools, self.workspace, self.config)
            self.fake_install('0.0.0')
            with self.assertRaises(ValueError):
                pixel.watch_command(self.tools, self.workspace, self.config)
            run.assert_not_called()

    def test_install_pins_version_skips_lifecycle_scripts_and_reuses_existing_package(self):
        def npm_install(*args, **kwargs):
            self.fake_install()
            return subprocess.CompletedProcess(args[0],0)
        with patch.object(pixel, 'node_binary', return_value='node-test'), \
                patch.object(pixel.shutil, 'which', return_value='npm-test'), \
                patch.object(pixel.subprocess, 'run', side_effect=npm_install) as run:
            pixel.install(self.tools, self.config)
            command = run.call_args.args[0]
            self.assertIn('--ignore-scripts', command)
            self.assertIn('--omit=optional', command)
            self.assertEqual(command[-1], 'pixel-agents@'+pixel.VERSION)
            pixel.install(self.tools, self.config)
            self.assertEqual(run.call_count,1)

    def test_old_node_and_invalid_workspace_fail_without_launch(self):
        with patch.object(pixel.shutil, 'which', return_value='node-test'), \
                patch.object(pixel.subprocess, 'run', return_value=subprocess.CompletedProcess([],0,'v18.20.0\n','')):
            with self.assertRaises(ValueError):
                pixel.node_binary()
        self.fake_install()
        pixel.initialize_observer_settings(self.config)
        with patch.object(pixel, 'node_binary', return_value='node-test'):
            with self.assertRaises(ValueError):
                pixel.watch_command(self.tools, self.base, self.config)
            with self.assertRaises(ValueError):
                pixel.watch_command(self.tools, self.workspace, self.config, 65536)


if __name__ == '__main__':
    unittest.main()
