from pathlib import Path
import json
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import brainova as b
from localization import normalize
from check_repo import check_locales

ROOT = Path(__file__).resolve().parents[1]


class LanguageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / 'yarismalar/_sablon', self.root / 'yarismalar/_sablon')
        shutil.copytree(ROOT / 'brainova/sablonlar/en', self.root / 'brainova/sablonlar/en')
        b.initialize(self.root, 'english-demo', 'en')
        self.path = b.workspace(self.root, 'english-demo')

    def write(self, name, content):
        path = self.path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8', newline='\n')

    def ready(self):
        self.write('01-brief.md', '# Brief\nFictional source. One person and a small physical trial.')
        self.write('01-rubrik.md', '# Rubric\nFeasibility 100%, accepted for this fixture.')
        self.write('05-secim.md', '# U-01\nA physical sharing desk. No app.')
        b.main(['--root', str(self.root), 'approve-brief', 'english-demo'])

    def report(self, role='cto', verdict='conditional', score='7/10', legacy=False):
        active = b.load(self.path)['active_round']
        if legacy:
            content = (f'**Değerlendirilen sürüm:** {active["input"]}\n'
                       f'**Girdi SHA256:** {active["input_sha256"]}\n'
                       f'**Tur:** {active["id"]}\n**Tarih:** 2030-01-01\n'
                       '\n## Karar\nŞartlı\n## Puan\n7/10 — kurgu rapor.')
        else:
            content = (f'**Input:** {active["input"]}\n**Input SHA256:** {active["input_sha256"]}\n'
                       f'**Round:** {active["id"]}\n**Date:** 2030-01-01\n'
                       f'**Verdict:** {verdict}\n**Score:** {score}\n'
                       '\n## Assessment\nConditional: a fictional review; no actual pilot.')
        self.write(f'06-degerlendirme/{role}.md', content)

    def test_english_initialization_localizes_templates_and_status(self):
        state = b.load(self.path)
        self.assertEqual(state['language'], 'en')
        self.assertIn('# User direction', (self.path / '00-yonelim.md').read_text(encoding='utf-8'))
        self.assertIn('# Individual or team', (self.path / '00-ekip.md').read_text(encoding='utf-8'))
        self.assertFalse(b.filled(self.path / '00-ekip.md'))
        self.assertIn('# Status:', (self.path / 'durum.md').read_text(encoding='utf-8'))
        self.assertEqual(b.inspect(self.path)['next'], 'Complete the brief/rubric and obtain user approval.')

    def test_unsupported_language_never_creates_partial_workspace(self):
        with self.assertRaises(ValueError):
            b.initialize(self.root, 'unsupported-demo', 'de')
        self.assertFalse((self.root / 'yarismalar/unsupported-demo').exists())
        self.assertEqual(normalize('EN_us'), 'en')
        with self.assertRaises(ValueError):
            normalize(None)

    def test_english_route_alias_preserves_canonical_state_id(self):
        b.main(['--root', str(self.root), 'route', 'english-demo', 'existing-idea'])
        self.assertEqual(b.load(self.path)['route'], 'fikrim-var')

    def test_english_reports_resume_without_turkish_headings(self):
        self.ready()
        b.start_round(self.path, ['cto', 'hedef-kullanici'])
        self.report('cto')
        status = b.start_round(self.path)
        self.assertEqual(status['active_round']['pending_roles'], ['hedef-kullanici'])
        self.report('hedef-kullanici')
        self.assertEqual(b.inspect(self.path)['active_round']['stage'], 'moderator_pending')
        self.assertIn('run only the moderator', b.inspect(self.path)['next'])

    def test_mixed_legacy_and_canonical_reports_can_close_an_english_round(self):
        self.ready()
        b.start_round(self.path, ['cto', 'hedef-kullanici'])
        self.report('cto')
        self.report('hedef-kullanici', legacy=True)
        active = b.load(self.path)['active_round']
        self.write(active['output'], f'**Round:** 1\n**Input:** {active["input"]}\n'
                   f'**Input SHA256:** {active["input_sha256"]}\n**Date:** 2030-01-01\n'
                   '\n# Synthesis\nThe proposal preserves the user’s no-app constraint.')
        status = b.close_round(self.path)
        self.assertEqual(status['completed_rounds'], 1)
        self.assertEqual(status['latest_card'], '07-sentez-v1.md')
        self.assertTrue((self.path / '06-degerlendirme/arsiv/tur-1/hedef-kullanici.md').is_file())

    def test_language_switch_preserves_round_approval_reports_and_user_card(self):
        self.ready()
        b.start_round(self.path, ['cto'])
        self.report()
        before = b.load(self.path)
        original_files = {name: b.digest(self.path / name) for name in
                          ['01-brief.md', '01-rubrik.md', '05-secim.md', '06-degerlendirme/cto.md']}
        b.set_language(self.path, 'tr')
        after = b.load(self.path)
        self.assertEqual(after['active_round'], before['active_round'])
        self.assertEqual(after['brief_approval'], before['brief_approval'])
        for name, sha in original_files.items():
            self.assertEqual(b.digest(self.path / name), sha)
        self.assertEqual(b.inspect(self.path)['active_round']['stage'], 'moderator_pending')
        self.assertIn('# Durum:', (self.path / 'durum.md').read_text(encoding='utf-8'))
        self.assertIn('Çıktı dili', (self.path / '00-yonelim.md').read_text(encoding='utf-8'))

    def test_legacy_state_without_language_is_read_only_and_defaults_to_turkish(self):
        state = b.load(self.path)
        state.pop('language')
        b.atomic_write(self.path / 'durum.json', json.dumps(state))
        before = (self.path / 'durum.json').read_bytes()
        self.assertEqual(b.inspect(self.path)['language'], 'tr')
        self.assertEqual((self.path / 'durum.json').read_bytes(), before)

    def test_english_presentation_headers_and_staleness(self):
        self.ready()
        self.write('08-sunum/sunum-plani.md', '**Source card:** 05-secim.md\n'
                   f'**Input SHA256:** {b.digest(self.path / "05-secim.md")}\n**Date:** 2030-01-01\n# Plan')
        self.assertEqual(b.inspect(self.path)['presentation']['sunum-plani.md'], 'current')
        self.write('05-secim.md', '# U-02\nA changed user choice.')
        self.assertEqual(b.inspect(self.path)['presentation']['sunum-plani.md'], 'stale')

    def test_conflicting_bilingual_metadata_and_bad_machine_values_are_rejected(self):
        self.ready()
        active = b.start_round(self.path, ['cto'])['active_round']
        for verdict, score in [('Conditional', '7/10'), ('conditional', '11/10'), ('conditional', '7/10 — text')]:
            self.report(verdict=verdict, score=score)
            self.assertFalse(b.valid_report(self.path, 'cto', active))
        self.report()
        report = self.path / '06-degerlendirme/cto.md'
        report.write_text('**Değerlendirilen sürüm:** another-card.md\n' + report.read_text(encoding='utf-8'), encoding='utf-8')
        self.assertFalse(b.valid_report(self.path, 'cto', active))

    def test_locale_files_have_matching_keys_and_placeholders(self):
        shutil.copytree(ROOT / 'brainova/locales', self.root / 'brainova/locales')
        self.assertEqual(check_locales(self.root), [])
        path = self.root / 'brainova/locales/en.json'
        english = json.loads(path.read_text(encoding='utf-8'))
        english['messages']['review_scope'] = 'Reviews: {wrong_placeholder}'
        path.write_text(json.dumps(english), encoding='utf-8')
        self.assertTrue(any('review_scope' in error for error in check_locales(self.root)))


if __name__ == '__main__':
    unittest.main()
