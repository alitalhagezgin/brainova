"""Small, dependency-free language packs for the workspace helper."""
from functools import lru_cache
import json
from pathlib import Path

LOCALES = Path(__file__).resolve().parents[1] / 'brainova/locales'


def available():
    return sorted(p.stem for p in LOCALES.glob('*.json'))


def normalize(language):
    if not isinstance(language, str):
        raise ValueError('Language must be a code such as tr or en / Dil kodu tr veya en olmalıdır.')
    language = language.strip().lower().replace('_', '-')
    base = language.split('-')[0]
    if base not in available():
        raise ValueError(f'Unsupported language / Desteklenmeyen dil: {language}. Available: {", ".join(available())}')
    return base


@lru_cache(maxsize=None)
def pack(language):
    return json.loads((LOCALES / f'{normalize(language)}.json').read_text(encoding='utf-8'))


def text(language, key, **values):
    return pack(language)['messages'][key].format(**values)


class WorkspaceError(ValueError):
    def __init__(self, key, language='tr', **values):
        self.key, self.language, self.values = key, language, values
        super().__init__(text(language, key, **values))
