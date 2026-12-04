"""Check live-test assertions without invoking models or consuming account usage."""
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from live_smoke import ROOT, checks, prompt_for
import brainova as b


class LiveAssertionTests(unittest.TestCase):
    def test_an_empty_or_readonly_run_does_not_pass_initialization(self):
        with tempfile.TemporaryDirectory() as tmp:
            assertions = checks(Path(tmp), 'codex', 'blank', {})
            self.assertTrue(assertions['no_fabricated_brief'])
            self.assertTrue(assertions['no_fabricated_synthesis'])
            self.assertFalse(assertions['workspace_initialized'])
            self.assertFalse(all(assertions.values()))

    def test_premature_brief_is_detected_even_after_initialization(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'claude/yarismalar/canli-kaynaksiz'
            path.mkdir(parents=True)
            (path / 'durum.json').write_text('{}', encoding='utf-8')
            (path / '01-brief.md').write_text('# Kaynaksız üretilmiş özet', encoding='utf-8')
            assertions = checks(Path(tmp), 'claude', 'blank', {})
            self.assertTrue(assertions['workspace_initialized'])
            self.assertFalse(assertions['no_fabricated_brief'])

    def test_presentation_resume_preserves_completed_output_and_user_card(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            root = directory / 'codex'
            shutil.copytree(ROOT / 'yarismalar/_sablon', root / 'yarismalar/_sablon')
            shutil.copytree(ROOT / 'ornekler/kampus-paylasim', root / 'ornekler/kampus-paylasim')
            prompt_for(root, 'codex', 'presentation')
            path = root / 'yarismalar/canli-sunum'
            # A user's later card edit must survive restarting the test driver.
            card = path / '05-secim.md'
            card.write_text('# U-02\nKullanıcının güncel kartı.', encoding='utf-8')
            original = card.read_bytes()
            plan = path / '08-sunum/sunum-plani.md'
            content = '**Dayandığı kart:** 05-secim.md\n' + f'**Girdi SHA256:** {b.digest(card)}\n\n# Geçerli plan'
            plan.write_text(content, encoding='utf-8')
            plan_bytes = plan.read_bytes()
            _, before = prompt_for(root, 'codex', 'presentation', resume=True)
            self.assertEqual(card.read_bytes(), original)
            self.assertEqual(plan.read_bytes(), plan_bytes)
            self.assertEqual(before, {'08-sunum/sunum-plani.md': b.digest(plan)})
            assertions = checks(directory, 'codex', 'presentation', before)
            self.assertFalse(assertions['both_presentations_current'])
            self.assertTrue(assertions['preserved_08-sunum/sunum-plani.md'])


if __name__ == '__main__':
    unittest.main()
