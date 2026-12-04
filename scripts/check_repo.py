"""Validate the public Brainova catalog, adapters, skill and documentation links."""
from pathlib import Path
import json
import re
import sys
import tomllib
from string import Formatter

if __package__:
    from .build_adapters import expected_files
else:
    from build_adapters import expected_files

ROOT = Path(__file__).resolve().parents[1]


def check_locales(root):
    errors = []
    folder = root / 'brainova/locales'
    packs = {p.stem: json.loads(p.read_text(encoding='utf-8')) for p in folder.glob('*.json')}
    if not {'tr', 'en'} <= packs.keys():
        return ['Türkçe ve İngilizce dil paketleri gerekli.']
    baseline = packs['tr']['messages']
    def fields(value):
        return {field for _, field, _, _ in Formatter().parse(value) if field is not None}
    for code, data in packs.items():
        if not re.fullmatch(r'[a-z]{2,3}', code) or not data.get('name'):
            errors.append(f'Geçersiz dil paketi kimliği: {code}')
        messages = data.get('messages', {})
        if set(messages) != set(baseline):
            errors.append(f'Dil paketi mesajları eşleşmiyor: {code}')
        for key in messages.keys() & baseline.keys():
            if (not isinstance(messages[key], str) or not messages[key].strip()
                    or fields(messages[key]) != fields(baseline[key])):
                errors.append(f'Dil paketi alanları eşleşmiyor: {code}/{key}')
        if code != 'tr':
            for name in ('00-yonelim.md', '00-ekip.md'):
                template = root / 'brainova/sablonlar' / code / name
                if not template.is_file() or 'BRAINOVA_TEMPLATE' not in template.read_text(encoding='utf-8'):
                    errors.append(f'Dil şablonu veya işareti yok: {code}/{name}')
    return errors


def check(root=ROOT):
    errors = check_locales(root)
    catalog = json.loads((root / 'brainova/katalog.json').read_text(encoding='utf-8'))
    for kind, folder in (('roles', 'roller'), ('workflows', 'akislar')):
        names = [item['name'] for item in catalog[kind]]
        if len(names) != len(set(names)):
            errors.append(f'Katalogda tekrarlanan {kind} adı.')
        for item in catalog[kind]:
            if not item.get('description_en'):
                errors.append(f'İngilizce keşif açıklaması yok: {item["name"]}')
            for alias in item.get('aliases', []):
                if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', alias):
                    errors.append(f'Geçersiz komut takma adı: {alias}')
            if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', item['name']):
                errors.append(f'Geçersiz ad: {item["name"]}')
            path = root / 'brainova' / folder / (item['name'] + '.md')
            if not path.is_file() or not path.read_text(encoding='utf-8').strip():
                errors.append(f'Ortak kaynak yok/boş: {path.relative_to(root)}')
    for rel, expected in expected_files(root).items():
        path = root / rel
        if not path.is_file() or path.read_text(encoding='utf-8') != expected:
            errors.append(f'Giriş ortak kaynaktan üretilmeli: {rel}')
        elif path.suffix == '.toml':
            data = tomllib.loads(expected)
            if not all(data.get(key) for key in ('name', 'description', 'developer_instructions')):
                errors.append(f'Codex agent alanları eksik: {rel}')
    skill = root / '.agents/skills/brainova/SKILL.md'
    skill_text = skill.read_text(encoding='utf-8')
    if not re.match(r'---\nname: brainova\ndescription: [^\n]+\n---\n', skill_text):
        errors.append('Brainova skill frontmatter geçersiz.')
    public = [root / name for name in ('README.md', 'README.en.md', 'CLAUDE.md', 'AGENTS.md',
                                      'CONTRIBUTING.md', 'CONTRIBUTING.en.md', 'CHANGELOG.md')]
    for folder in ('brainova', 'docs', 'ornekler', '.agents'):
        public += list((root / folder).rglob('*.md'))
    for path in public:
        if not path.is_file():
            errors.append(f'Belge yok: {path.relative_to(root)}')
            continue
        text = path.read_text(encoding='utf-8')
        for link in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)', text):
            link = link.split('#', 1)[0]
            if not link or re.match(r'[a-z]+:', link, re.I):
                continue
            dest = (path.parent / link).resolve()
            if not dest.is_relative_to(root.resolve()) or not dest.exists():
                errors.append(f'Kırık/harici yerel bağlantı: {path.relative_to(root)} → {link}')
    return errors


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    problems = check()
    print('\n'.join(problems) if problems else 'Katalog, iki araç girişi, skill ve belge bağlantıları doğrulandı.')
    sys.exit(bool(problems))
