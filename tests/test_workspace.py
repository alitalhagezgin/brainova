"""Observable workspace behavior shared by both adapters; no model or private data."""
from pathlib import Path
import json
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import brainova as b

ROOT = Path(__file__).resolve().parents[1]


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / 'yarismalar/_sablon', self.root / 'yarismalar/_sablon')
        b.initialize(self.root, 'kurgu-kamp')
        self.path = b.workspace(self.root, 'kurgu-kamp')

    def write(self, name, content):
        path = self.path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')

    def prepare(self):
        self.write('01-brief.md', '# Kurgu kamp\nÖğrencilerin kaynak paylaşımı; tüm bilgiler kurgudur.')
        self.write('01-rubrik.md', '# Rubrik\nKullanıcı hedefi 100; tahmini ve kabul edildi.')
        b.main(['--root', str(self.root), 'approve-brief', 'kurgu-kamp'])
        self.write('05-secim.md', '# U-01\nKullanıcının kendi seçimi: kitap paylaşım masası.')

    def report(self, role, active=None):
        active = active or b.load(self.path)['active_round']
        self.write(f'06-degerlendirme/{role}.md',
                   f'**Değerlendirilen sürüm:** {active["input"]}\n'
                   f'**Girdi SHA256:** {active["input_sha256"]}\n**Tur:** {active["id"]}\n**Tarih:** 2030-01-01\n'
                   '\n## Karar\nŞartlı\n## Puan\n7/10 — kurgu kapsamı için test.')

    def synthesis(self):
        a = b.load(self.path)['active_round']
        self.write(a['output'], f'**Tur:** {a["id"]}\n**Girdi:** {a["input"]}\n'
                   f'**Girdi SHA256:** {a["input_sha256"]}\n**Tarih:** 2030-01-01\n'
                   '\n## Yeni fikir kartı\nKullanıcının yönü korunuyor; öneri, onay değil.')

    def test_fresh_start_has_no_fake_outputs_or_sources(self):
        status = b.inspect(self.path)
        self.assertEqual(status['source_files'], [])
        self.assertIsNone(status['latest_card'])
        self.assertFalse(status['brief_approved'])
        self.assertFalse((self.path / '07-sentez-v1.md').exists())
        self.assertFalse((self.path / '05-secim.md').exists())

    def test_init_never_overwrites_an_existing_workspace(self):
        self.write('00-kaynak/not.md', 'Kullanıcının belgesi')
        with self.assertRaises(ValueError):
            b.initialize(self.root, 'kurgu-kamp')
        self.assertEqual((self.path / '00-kaynak/not.md').read_text(encoding='utf-8'), 'Kullanıcının belgesi')

    def test_slugs_cannot_escape_or_use_reserved_names(self):
        for slug in ('../x', 'a/b', 'a\\b', 'C:\\x', 'şenlik', 'Yarisma', 'a--b', '_sablon', 'nul', 'com1', 'a' * 65):
            with self.subTest(slug=slug), self.assertRaises(ValueError):
                b.workspace(self.root, slug)

    def test_symlink_escape_is_rejected_when_supported(self):
        with tempfile.TemporaryDirectory() as outside:
            link = self.root / 'yarismalar' / 'outside'
            try:
                link.symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest('Bu ortam symlink oluşturmaya izin vermiyor.')
            with self.assertRaises(ValueError):
                b.workspace(self.root, 'outside')

    def test_comments_are_not_cards_or_sources(self):
        self.prepare()
        self.write('07-sentez-v1.md', '<!-- Henüz boş — şablon. -->')
        self.write('00-kaynak/rehber.md', '<!-- Kaynağı buraya koy. -->')
        status = b.start_round(self.path, ['cto'])
        self.assertEqual(status['active_round']['input'], '05-secim.md')
        self.assertEqual(status['active_round']['output'], '07-sentez-v1.md')
        self.assertEqual(status['source_files'], [])

    def test_filled_files_do_not_create_approval(self):
        self.write('01-brief.md', '# Dolu brief')
        self.write('01-rubrik.md', '# Dolu rubrik')
        self.write('05-secim.md', '# Dolu seçim')
        with self.assertRaises(ValueError):
            b.start_round(self.path, ['cto'])

    def test_brief_edits_invalidate_approval(self):
        self.prepare()
        self.write('01-rubrik.md', '# Yeni ağırlıklar')
        self.assertFalse(b.inspect(self.path)['brief_approved'])
        with self.assertRaises(ValueError):
            b.start_round(self.path, ['cto'])

    def test_own_idea_needs_no_generation_or_pool(self):
        self.prepare()
        b.main(['--root', str(self.root), 'route', 'kurgu-kamp', 'fikrim-var'])
        status = b.start_round(self.path, ['cto', 'hedef-kullanici'])
        self.assertEqual(status['route'], 'fikrim-var')
        self.assertEqual(status['active_round']['roles'], ['cto', 'hedef-kullanici'])
        self.assertFalse((self.path / '03-havuz.md').exists())

    def test_only_missing_selected_roles_resume(self):
        self.prepare()
        b.start_round(self.path, ['cto', 'hedef-kullanici'])
        self.report('cto')
        report_bytes = (self.path / '06-degerlendirme/cto.md').read_bytes()
        resumed = b.start_round(self.path)
        self.assertEqual(resumed['active_round']['pending_roles'], ['hedef-kullanici'])
        self.assertEqual((self.path / '06-degerlendirme/cto.md').read_bytes(), report_bytes)
        self.report('hedef-kullanici')
        self.assertEqual(b.start_round(self.path)['active_round']['stage'], 'moderator_pending')

    def test_no_new_round_after_synthesis_before_archiving(self):
        self.prepare()
        original = b.start_round(self.path, ['cto'])['active_round']
        self.report('cto')
        self.synthesis()
        resumed = b.start_round(self.path)['active_round']
        self.assertEqual(resumed['stage'], 'archive_pending')
        self.assertEqual(resumed['input'], original['input'])
        self.assertEqual(resumed['output'], original['output'])
        self.assertEqual(resumed['id'], original['id'])

    def test_hash_mismatch_and_changed_input_are_detected(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        active = {**b.load(self.path)['active_round'], 'input_sha256': '0' * 64}
        self.report('cto', active)
        self.assertEqual(b.inspect(self.path)['active_round']['pending_roles'], ['cto'])
        self.write('05-secim.md', '# Kullanıcı yeni bir fikir yazdı')
        self.assertEqual(b.inspect(self.path)['active_round']['stage'], 'input_changed')
        with self.assertRaises(ValueError):
            b.close_round(self.path)

    def test_metadata_only_or_out_of_range_report_is_not_complete(self):
        self.prepare()
        active = b.start_round(self.path, ['cto'])['active_round']
        self.write('06-degerlendirme/cto.md', f'**Değerlendirilen sürüm:** {active["input"]}\n'
                   f'**Girdi SHA256:** {active["input_sha256"]}\n**Tur:** 1\n**Tarih:** 2030-01-01\n')
        self.assertEqual(b.inspect(self.path)['active_round']['pending_roles'], ['cto'])
        self.report('cto')
        report = self.path / '06-degerlendirme/cto.md'
        report.write_text(report.read_text(encoding='utf-8').replace('7/10', '17/10'), encoding='utf-8')
        self.assertEqual(b.inspect(self.path)['active_round']['pending_roles'], ['cto'])

    def test_partial_round_archives_existing_old_reports_without_requiring_them(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        self.report('cto')
        self.write('06-degerlendirme/yatirimci.md', '# Eski yatırımcı raporu; bu tur güncel değil.')
        self.synthesis()
        result = b.close_round(self.path)
        self.assertIsNone(result['active_round'])
        archive = self.path / '06-degerlendirme/arsiv/tur-1'
        self.assertTrue((archive / 'yatirimci.md').exists())
        self.assertTrue((archive / '05-secim.md').exists())
        self.assertTrue((archive / '07-sentez-v1.md').exists())
        b.close_round(self.path)
        self.assertEqual(len(b.load(self.path)['rounds']), 1)
        self.assertEqual(b.start_round(self.path, ['cto'])['active_round']['input'], '07-sentez-v1.md')

    def test_interrupted_archiving_resumes_without_duplicate_history(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        self.report('cto')
        self.synthesis()
        original = b.atomic_write
        def interrupt(path, content):
            if path.name == '_tur.json':
                raise OSError('Simüle kesinti')
            return original(path, content)
        with patch.object(b, 'atomic_write', side_effect=interrupt), self.assertRaises(OSError):
            b.close_round(self.path)
        self.assertEqual(b.inspect(self.path)['active_round']['stage'], 'archive_pending')
        b.close_round(self.path)
        self.assertEqual(len(b.load(self.path)['rounds']), 1)

    def test_archive_collision_is_not_overwritten(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        self.report('cto')
        self.synthesis()
        self.write('06-degerlendirme/arsiv/tur-1/cto.md', 'Korunacak eski kopya')
        with self.assertRaises(ValueError):
            b.close_round(self.path)
        self.assertEqual((self.path / '06-degerlendirme/arsiv/tur-1/cto.md').read_text(encoding='utf-8'), 'Korunacak eski kopya')

    def test_direct_presentation_and_staleness_without_evaluation(self):
        self.prepare()
        b.main(['--root', str(self.root), 'route', 'kurgu-kamp', 'sunum'])
        self.write('08-sunum/sunum-plani.md', '**Dayandığı kart:** 05-secim.md\n'
                   f'**Girdi SHA256:** {b.digest(self.path / "05-secim.md")}\n# Plan\nKurgu plan.')
        self.assertEqual(b.inspect(self.path)['presentation']['sunum-plani.md'], 'current')
        self.write('05-secim.md', '# Değişen kullanıcı kartı')
        self.assertEqual(b.inspect(self.path)['presentation']['sunum-plani.md'], 'stale')
        self.assertEqual(b.load(self.path)['rounds'], [])

    def test_cancel_preserves_reports_and_uses_new_round_id(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        self.report('cto')
        b.cancel_round(self.path, 'Kullanıcı yön değiştirdi')
        self.assertTrue((self.path / '06-degerlendirme/arsiv/tur-1/cto.md').exists())
        self.write('05-secim.md', '# Yeni yön')
        self.assertEqual(b.start_round(self.path, ['cto'])['active_round']['id'], 2)

    def test_invalid_roles_are_rejected(self):
        self.prepare()
        for roles in ([], ['cto', 'cto'], ['bilinmeyen']):
            with self.subTest(roles=roles), self.assertRaises(ValueError):
                b.start_round(self.path, roles)

    def test_reselection_returns_to_user_card_instead_of_old_synthesis(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        self.report('cto')
        self.synthesis()
        b.close_round(self.path)
        self.write('05-secim.md', '# U-02\nKullanıcı farklı bir fikir seçti.')
        self.assertEqual(b.inspect(self.path)['latest_card'], '05-secim.md')
        active = b.start_round(self.path, ['cto'])['active_round']
        self.assertEqual(active['input'], '05-secim.md')
        self.assertEqual(active['output'], '07-sentez-v2.md')

    def test_cancelled_reports_are_not_reused_for_new_round_with_same_input(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        self.report('cto')
        b.cancel_round(self.path, 'Aynı kartı farklı bağlamla tekrar değerlendir')
        active = b.start_round(self.path, ['cto'])['active_round']
        self.assertEqual(active['id'], 2)
        self.assertEqual(active['pending_roles'], ['cto'])

    def test_user_edit_of_completed_synthesis_invalidates_downstream_outputs(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        self.report('cto')
        self.synthesis()
        b.close_round(self.path)
        previous_hash = b.digest(self.path / '07-sentez-v1.md')
        self.write('07-sentez-v1.md', '# Kullanıcı yeni kısıtı bu karta ekledi.')
        self.assertEqual(b.inspect(self.path)['latest_card'], '07-sentez-v1.md')
        active = b.start_round(self.path, ['cto'])['active_round']
        self.assertNotEqual(active['input_sha256'], previous_hash)
        archive = self.path / '06-degerlendirme/arsiv/tur-1/07-sentez-v1.md'
        self.assertEqual(b.digest(archive), previous_hash)

    def test_brief_change_during_round_requires_resolving_context(self):
        self.prepare()
        b.start_round(self.path, ['cto'])
        self.report('cto')
        self.write('01-rubrik.md', '# Kullanıcı ağırlıkları değiştirdi')
        b.main(['--root', str(self.root), 'approve-brief', 'kurgu-kamp'])
        self.assertEqual(b.inspect(self.path)['active_round']['stage'], 'context_changed')
        with self.assertRaises(ValueError):
            b.close_round(self.path)

    def test_status_is_read_only_and_legacy_is_not_migrated(self):
        before = {p: p.read_bytes() for p in self.path.rglob('*') if p.is_file()}
        b.inspect(self.path)
        self.assertEqual(before, {p: p.read_bytes() for p in self.path.rglob('*') if p.is_file()})
        legacy = b.workspace(self.root, 'eski-kamp')
        legacy.mkdir()
        (legacy / '05-secim.md').write_text('# Eski seçim', encoding='utf-8')
        self.assertTrue(b.inspect(legacy)['legacy'])
        self.assertFalse((legacy / 'durum.json').exists())


if __name__ == '__main__':
    unittest.main()
