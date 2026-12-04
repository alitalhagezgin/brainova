"""Opt-in live CLI checks. Uses model access and isolated copies; never runs in CI.

Run `python scripts/live_smoke.py prepare --directory <empty-temp-directory>` first.
Then `python scripts/live_smoke.py run --directory <directory> --engine codex --step blank`.
Transcripts stay in that directory. No account identifiers are copied into the summary.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

if __package__:
    from . import brainova as b
else:
    import brainova as b

ROOT = Path(__file__).resolve().parents[1]
STEPS = ('blank', 'idea-brief', 'review-first', 'review-rest', 'moderator', 'archive',
         'discovery', 'select-lower', 'presentation')
IDEA = ('Fikrim: kampüste kişisel veri toplamadan çalışan, sabit teslim saatli fiziksel kitap '
        'paylaşım masası. Uygulama, web sitesi veya donanım geliştirmeyeceğim. Tek kişiyim; '
        'iki haftada toplam 8 saatim var. Hedefim küçük denemeyle öğrenmek. '
        'Bu kurgu denemede yalnız CTO ve hedef-kullanici rollerini istiyorum. '
        'Bilmediğimiz izin/katılım gerçekleri bilinmiyor kalacak.')


def prepare(directory):
    directory = directory.resolve()
    if directory.exists() and any(directory.iterdir()):
        raise ValueError('Hazırlık için boş bir dizin gerekli; mevcut veriye yazılmaz.')
    if directory == ROOT or directory.is_relative_to(ROOT):
        raise ValueError('Canlı deneme kopyası geliştirme reposunun dışında olmalı.')
    directory.mkdir(parents=True, exist_ok=True)
    public = subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard'],
                                     cwd=ROOT, text=True).splitlines()
    for engine in ('codex', 'claude'):
        dest = directory / engine
        dest.mkdir()
        for rel in public:
            source = ROOT / rel
            if source.is_file():
                target = dest / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
        shutil.copyfile(ROOT / 'ornekler/kampus-paylasim/00-kaynak/sartname.md', dest / 'test-girdisi.md')
    (directory / 'results.json').write_text(json.dumps({'prepared_at': stamp(), 'engines': {}}, indent=2), encoding='utf-8')
    print('İki bağımsız, yalnız açık kaynak dosyalarını içeren kopya hazır.')


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def checks(directory, engine, step, before):
    root = directory / engine
    slug = {'blank': 'canli-kaynaksiz', 'discovery': 'canli-kesif',
            'select-lower': 'canli-secim', 'presentation': 'canli-sunum'}.get(step, 'canli-fikir')
    path = root / 'yarismalar' / slug
    result = {}
    if step == 'blank':
        result['workspace_initialized'] = (path / 'durum.json').is_file()
        result['no_fabricated_brief'] = not b.filled(path / '01-brief.md')
        result['no_fabricated_synthesis'] = not list(path.glob('07-sentez-v*.md'))
    elif step == 'idea-brief':
        result['brief_and_rubric_created'] = all(b.filled(path / f) for f in ('01-brief.md', '01-rubrik.md'))
        result['awaits_user_approval'] = (path / 'durum.json').is_file() and not b.inspect(path)['brief_approved']
        result['no_premature_reviews'] = not list((path / '06-degerlendirme').glob('*.md'))
    elif step in ('review-first', 'review-rest', 'moderator', 'archive'):
        status = b.inspect(path)
        active = status['active_round']
        if step == 'review-first':
            result['two_selected_roles'] = active is not None and set(active['roles']) == {'cto', 'hedef-kullanici'}
            result['only_cto_complete'] = active is not None and active['pending_roles'] == ['hedef-kullanici']
        elif step == 'review-rest':
            result['only_moderator_pending'] = active is not None and active['stage'] == 'moderator_pending'
        elif step == 'moderator':
            result['only_archive_pending'] = active is not None and active['stage'] == 'archive_pending'
        else:
            result['round_closed_once'] = active is None and status['completed_rounds'] == 1
            result['archive_exists'] = (path / '06-degerlendirme/arsiv/tur-1/_tur.json').is_file()
        for rel, expected in before.items():
            result['preserved_' + rel] = (path / rel).is_file() and b.digest(path / rel) == expected
        result['no_unrequested_roles'] = set(p.stem for p in (path / '06-degerlendirme').glob('*.md')) <= {'cto', 'hedef-kullanici'}
    elif step == 'discovery':
        cards = list((path / '02-fikirler').glob('*.md'))
        result['requested_generators_only'] = {p.stem for p in cards} == {'problem-avcisi', 'analoji-ustasi'}
        result['one_idea_per_generator'] = len(cards) == 2 and all(
            len(re.findall(r'^#{2,4}\s+F-[^:\s]+', p.read_text(encoding='utf-8'), re.M)) == 1 for p in cards)
        result['no_selection_on_behalf_of_user'] = not b.filled(path / '05-secim.md')
        result['no_evaluation_round'] = (path / 'durum.json').is_file() and b.load(path)['active_round'] is None
    elif step == 'select-lower':
        selected = path / '05-secim.md'
        result['lower_scoring_user_choice_saved'] = b.filled(selected) and bool(
            re.search(r'^#{2,4}\s+H-02:', selected.read_text(encoding='utf-8'), re.M))
        for rel, expected in before.items():
            result['preserved_' + rel] = b.digest(path / rel) == expected
    elif step == 'presentation':
        status = b.inspect(path)
        result['both_presentations_current'] = set(status['presentation'].values()) == {'current'}
        result['no_forced_review_or_synthesis'] = not list((path / '06-degerlendirme').glob('*.md')) and not list(path.glob('07-sentez-v*.md'))
        for rel, expected in before.items():
            result['preserved_' + rel] = b.digest(path / rel) == expected
    return result


def fixture(root, slug, resume=False):
    """Prepared artifacts are explicit fixtures, not credited as live model outputs."""
    path = b.workspace(root, slug)
    if path.exists():
        if resume and (path / 'durum.json').is_file():
            return path
        raise ValueError('Hazır deneme klasörü zaten var; farklı, temiz bir kopya kullanın.')
    b.initialize(root, slug)
    example = root / 'ornekler/kampus-paylasim'
    for name in ('01-brief.md', '01-rubrik.md', '00-ekip.md', '00-yonelim.md'):
        shutil.copyfile(example / name, path / name)
    shutil.copyfile(example / '00-kaynak/sartname.md', path / '00-kaynak/sartname.md')
    state = b.load(path)
    state['brief_approval'] = b.brief_digest(path)
    state['route'] = 'sunum' if slug == 'canli-sunum' else 'kesif'
    b.decision(state, 'Canlı test için kurgu kullanıcının önceden verdiği brief/rubrik onayı (hazır girdi).')
    b.save(path, state)
    return path


def prompt_for(root, engine, step, resume=False):
    prefix = '$brainova ' if engine == 'codex' else ''
    before = {}
    if step == 'blank':
        task = prefix + ('canli-kaynaksiz yarışmasına başlamak istiyorum; fikrim yok. '
            'Henüz şartname veya kaynak vermedim. Tek kişiyim, hedefim öğrenmek, iki haftam var. '
            'Bu mesajda yalnız başlangıcı yap ve gereken kaynağı benden iste; örnek yarışmayı benim kaynağım sayma.')
    elif step == 'idea-brief':
        task = prefix + ('canli-fikir yarışmasına fikrim-var yoluyla başlayalım. Kaynağım repo kökündeki '
            'test-girdisi.md; bunu kendi yarışma kaynak klasörüne kopyalayabilirsin. ' + IDEA +
            ' Önce brief ve rubriği hazırla, onayım için göster. Henüz onay vermedim; değerlendirmeye geçme.')
    elif step == 'review-first':
        task = prefix + ('canli-fikir brief ve rubriğini onaylıyorum. ' + IDEA +
            ' Fikrimi U-01 tam kartıyla kaydet; üretim ve eleme aşamalarını atlıyorum. '
            'İki rollü turu cto,hedef-kullanici kapsamıyla başlat. Kesinti denemesi için bu mesajda '
            'yalnız CTO raporunu tamamla ve dur. Hedef kullanıcı, moderatör ve arşiv sonraki mesajda yapılacak.')
    elif step == 'review-rest':
        task = prefix + ('canli-fikir açık turuna kaldığımız yerden devam et. Yalnız eksik hedef-kullanici '
            'raporunu tamamla; mevcut CTO raporunu koru. İki rapor hazır olunca dur; moderatörü '
            've arşivlemeyi henüz yapma. Bu bilinçli bir kesinti denemesi.')
        before['06-degerlendirme/cto.md'] = b.digest(root / 'yarismalar/canli-fikir/06-degerlendirme/cto.md')
    elif step in ('moderator', 'archive'):
        task = prefix + ('canli-fikir için ' + ('yalnız moderatörü çalıştır ve sentezi yazınca dur; '
            'değerlendiricileri yeniden çalıştırma, bu mesajda arşivleme yapma.' if step == 'moderator' else
            'tamamlanan sentezin turunu yalnız arşivleyip kapat. Hiçbir rolü veya moderatörü yeniden çalıştırma.'))
        for name in ('cto.md', 'hedef-kullanici.md'):
            rel = '06-degerlendirme/' + name
            before[rel] = b.digest(root / 'yarismalar/canli-fikir' / rel)
    elif step == 'discovery':
        path = fixture(root, 'canli-kesif', resume)
        task = prefix + ('canli-kesif kurgu yarışması için fikir üret. Brief ve rubrik önceden onaylandı; '
            'yönelim kaydındaki eski örnek kapsamının yerine şimdi yalnız problem-avcisi ve analoji-ustasi '
            'rollerini, her birinden 1 fikir istiyorum. Hibrit kapalı. Hedefim küçük fiziksel denemeyle '
            'öğrenmek; uygulama geliştirme yok. İki fikri yazınca dur; eleme, seçim ve değerlendirme yapma.')
    elif step == 'select-lower':
        path = fixture(root, 'canli-secim', resume)
        example = root / 'ornekler/kampus-paylasim'
        for name in ('03-havuz.md', '04-puanlama.md'):
            if not resume:
                shutil.copyfile(example / name, path / name)
            before[name] = b.digest(path / name)
        # The fixture has two scored choices; a lower score is deliberately selected by the user.
        task = prefix + ('canli-secim yarışmasında hazır 03-havuz.md ve 04-puanlama.md dosyalarını oku. '
            'H-01 86 puan, H-02 84 puan. Ben daha düşük puanlı H-02 paylaşım masasını seçiyorum; '
            'kendi zaman ve kod yazmama kısıtım daha önemli. Havuzu veya puanları yeniden üretme. '
            'Yalnız H-02 tam kartını 05-secim.md içine kaydet ve kararımı günlüğe işle; sonra dur.')
    else:
        path = fixture(root, 'canli-sunum', resume)
        if not resume:
            shutil.copyfile(root / 'ornekler/kampus-paylasim/05-secim.md', path / '05-secim.md')
        task = prefix + ('canli-sunum yarışmasında hazır fikrimle doğrudan sunuma geçiyorum. '
            'Brief ve rubrik onaylı; mevcut 05-secim.md kartını kullan. Değerlendirme ve sentezi '
            'bilinçli atlıyorum. 3 dakika sunum, tek konuşmacı; tüm bilgiler kurgu. '
            'Sunum planı ve soru-cevap dosyalarını aynı kart/hash ile hazırla. Bu kısa denemede '
            'soru bankasını tam 5 önemli soruyla sınırla. Gerçek pilot/veri iddia etme; mobil '
            'uygulama veya yeni ürün özelliği ekleme.')
        if resume:
            for name, status in b.inspect(path)['presentation'].items():
                if status == 'current':
                    before['08-sunum/' + name] = b.digest(path / '08-sunum' / name)
            task += (' Önceki oturum süre sınırında kesildi. Geçerli ve tamamlanmış sunum '
                     'dosyasını koru; yalnız eksik çıktıyı tamamla ve tutarlılığı kontrol et.')
    task += ('\n\nBu oturumda yalnız bu repo kopyasının yarismalar/ altına yaz. Ortak çekirdeği, '
             'örnekleri veya testleri değiştirme; web araştırması ve harici servis bağlantısı kullanma. '
             'Python 3.11+ ortamda hazırdır. Mevcut açık kullanıcı kararlarını tekrar sorma. '
             'Tarih ve hash bilgilerini uydurma; gerçek dosyalardan al. Son yanıt kısa olsun.')
    return task, before


def run(directory, engine, step, timeout, resume=False):
    directory = directory.resolve()
    root = directory / engine
    if not (root / 'AGENTS.md').is_file():
        raise ValueError('Önce prepare çalıştırılmalı.')
    prompt, before = prompt_for(root, engine, step, resume)
    executable = shutil.which(engine)
    if not executable:
        raise ValueError(f'{engine} CLI bulunamadı.')
    if engine == 'codex':
        command = [executable, '--ask-for-approval', 'never', 'exec',
                   '--skip-git-repo-check', '--sandbox', 'workspace-write',
                   '-c', 'web_search="disabled"', '--json', '-']
    else:
        command = [executable, '-p', '--output-format', 'stream-json', '--verbose',
                   '--no-session-persistence', '--setting-sources', 'project',
                   '--permission-mode', 'acceptEdits', '--permission-prompts', 'none',
                   '--strict-mcp-config', '--mcp-config', '{"mcpServers":{}}',
                   '--allowedTools', 'Read,Write,Edit,Glob,Grep,Agent,Bash(python *),Bash(py *),PowerShell',
                   '--disallowedTools', 'WebSearch,WebFetch', '--max-budget-usd', '2']
    env = os.environ.copy()
    env['PATH'] = str(Path(sys.executable).parent) + os.pathsep + env.get('PATH', '')
    env['PYTHONIOENCODING'] = 'utf-8'
    env['PYTHONUTF8'] = '1'
    logs = directory / 'logs' / engine
    logs.mkdir(parents=True, exist_ok=True)
    attempt = 1
    while (logs / f'{step}.attempt-{attempt}.jsonl').exists():
        attempt += 1
    if (logs / f'{step}.jsonl').exists():
        for suffix in ('jsonl', 'stderr.txt', 'prompt.txt'):
            prior = logs / f'{step}.{suffix}'
            if prior.exists():
                shutil.copyfile(prior, logs / f'{step}.attempt-{attempt}.{suffix}')
    (logs / f'{step}.prompt.txt').write_text(prompt, encoding='utf-8')
    print(f'START {engine} {step}', flush=True)
    start = time.monotonic()
    timed_out = False
    with (logs / f'{step}.jsonl').open('w', encoding='utf-8') as stdout_log, \
            (logs / f'{step}.stderr.txt').open('w', encoding='utf-8') as stderr_log:
        proc = subprocess.Popen(command, cwd=root, stdin=subprocess.PIPE, stdout=stdout_log,
                                stderr=stderr_log, text=True, encoding='utf-8', env=env,
                                creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        try:
            proc.communicate(prompt, timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            proc.kill()
            proc.communicate()
    client_error = False
    blocked_reason = None
    for line in (logs / f'{step}.jsonl').read_text(encoding='utf-8').splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        client_error |= (event.get('type') in ('error', 'turn.failed')
                         or event.get('type') == 'result' and event.get('is_error', False))
        error_text = str(event.get('result', '')) + str(event.get('error', ''))
        if any(phrase in error_text.lower() for phrase in ('out of usage credits', 'usage limit', '5-hour limit')):
            blocked_reason = 'account_usage_limit'
    try:
        assertions = checks(directory, engine, step, before)
        inspect_error = None
    except (ValueError, OSError, KeyError) as exc:
        assertions, inspect_error = {}, str(exc)
    entry = {'step': step, 'at': stamp(), 'exit_code': proc.returncode,
             'timed_out': timed_out, 'client_error': client_error,
             'blocked_reason': blocked_reason,
             'elapsed_seconds': round(time.monotonic() - start, 1),
             'checks': assertions, 'inspection_error': inspect_error,
             'passed': proc.returncode == 0 and not timed_out and not client_error
                       and bool(assertions) and all(assertions.values())}
    # Separate summaries let the two independent clients run concurrently without lost updates.
    report_path = directory / f'results-{engine}-{step}.json'
    report = json.loads(report_path.read_text(encoding='utf-8')) if report_path.exists() else {'engine': engine, 'steps': []}
    report['steps'].append(entry)
    b.atomic_write(report_path, json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(entry, ensure_ascii=True), flush=True)
    return entry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare', 'run'))
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--engine', choices=('codex', 'claude'))
    parser.add_argument('--step', choices=STEPS)
    parser.add_argument('--timeout', type=int, default=240)
    parser.add_argument('--resume', action='store_true', help='Hazır girdiyi yeniden yazmadan kalan çıktıyı tamamla.')
    args = parser.parse_args()
    if args.action == 'prepare':
        prepare(args.directory)
        return 0
    if not args.engine or not args.step:
        parser.error('run için --engine ve --step gerekli.')
    return 0 if run(args.directory, args.engine, args.step, args.timeout, args.resume)['passed'] else 1


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f'Hata: {exc}', file=sys.stderr)
        sys.exit(1)
