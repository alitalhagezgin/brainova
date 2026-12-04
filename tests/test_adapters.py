from pathlib import Path
import json
import sys
import tomllib
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_adapters import ROOT, expected_files
from check_repo import check
import brainova as b


class AdapterTests(unittest.TestCase):
    def test_both_tools_route_each_role_to_the_same_existing_source(self):
        catalog = json.loads((ROOT / 'brainova/katalog.json').read_text(encoding='utf-8'))
        for role in catalog['roles']:
            name = role['name']
            with self.subTest(role=name):
                source = ROOT / f'brainova/roller/{name}.md'
                claude = (ROOT / f'.claude/agents/{name}.md').read_text(encoding='utf-8')
                codex = tomllib.loads((ROOT / f'.codex/agents/{name}.toml').read_text(encoding='utf-8'))
                self.assertTrue(source.is_file())
                self.assertIn(source.relative_to(ROOT).as_posix(), claude)
                self.assertIn(source.relative_to(ROOT).as_posix(), codex['developer_instructions'])
                self.assertEqual(codex['name'], name)

    def test_generated_entries_are_current(self):
        for rel, expected in expected_files().items():
            with self.subTest(file=rel):
                self.assertEqual((ROOT / rel).read_text(encoding='utf-8'), expected)

    def test_public_contract_and_links(self):
        self.assertEqual(check(), [])

    def test_shared_example_has_portable_valid_hashes_and_user_choice(self):
        path = ROOT / 'ornekler/kampus-paylasim'
        status = b.inspect(path)
        self.assertTrue(status['brief_approved'])
        self.assertEqual(status['latest_card'], '07-sentez-v1.md')
        self.assertEqual(set(status['presentation'].values()), {'current'})
        state = b.load(path)
        active = state['rounds'][0]
        for role in active['roles']:
            self.assertTrue(b.valid_report(path, role, active))
        archive = path / active['archive']
        manifest = json.loads((archive / '_tur.json').read_text(encoding='utf-8'))
        for name, expected in manifest['files'].items():
            self.assertEqual(b.digest(archive / name), expected)

    def test_english_example_closes_with_canonical_metadata_and_valid_archive(self):
        path = ROOT / 'ornekler/campus-sharing-en'
        state = b.load(path)
        status = b.inspect(path)
        self.assertEqual(status['language'], 'en')
        self.assertEqual(status['completed_rounds'], 1)
        self.assertEqual(status['latest_card'], '07-sentez-v1.md')
        self.assertEqual(set(status['presentation'].values()), {'current'})
        active = state['rounds'][0]
        self.assertTrue(b.valid_report(path, 'cto', active))
        archive = path / active['archive']
        manifest = json.loads((archive / '_tur.json').read_text(encoding='utf-8'))
        for name, expected in manifest['files'].items():
            self.assertEqual(b.digest(archive / name), expected)

    def test_english_and_turkish_commands_target_the_same_workflow(self):
        catalog = json.loads((ROOT / 'brainova/katalog.json').read_text(encoding='utf-8'))
        for workflow in catalog['workflows']:
            target = 'brainova/akislar/' + workflow['name'] + '.md'
            for name in [workflow['name'], *workflow['aliases']]:
                with self.subTest(command=name):
                    self.assertIn(target, (ROOT / f'.claude/commands/{name}.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
