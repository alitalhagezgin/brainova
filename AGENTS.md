# Brainova

Brainova supports Turkish and English user-facing work. For English documentation read
`README.en.md` and `docs/en/`. Before any competition workflow, read `brainova/language.md`;
use the saved workspace language and stable machine metadata. Repo maintenance is not a
request to run a competition. English contributor instructions: `CONTRIBUTING.en.md`.

Bu repo, yarışma fikirleri için bir çalışma arkadaşıdır. Kullanıcı kararlarıyla çalışan
ortak çekirdeğin kaynakları `brainova/` altındadır; Claude Code ve Codex girişleri aynı çekirdeği kullanır.

## Yarışma isteği

Kullanıcı yarışmaya başlamak, fikir üretmek/değerlendirmek veya sunum hazırlamak istiyorsa
`brainova/kurallar.md`, `brainova/formatlar.md` ve yalnız ilgili `brainova/akislar/<ad>.md`
dosyasını oku. Akış adları `brainova/katalog.json` içindedir. Codex giriş noktası
`.agents/skills/brainova/SKILL.md` dosyasıdır; doğal dille istek de kabul edilir.
Rol devri yalnız bu akışın seçilmiş işleri için yapılır; repo bakımında kendiliğinden yarışma başlatma.

## Repo geliştirme

- Kalıcı gelişim planı ve kaldığımız yer [docs/gelisim-plani.md](docs/gelisim-plani.md)
  içinde; İngilizcesi [docs/en/development-plan.md](docs/en/development-plan.md).
  Kullanıcı plandan devam etmek istediğinde önce ilgili belgeyi ve mevcut Git durumunu oku.
  Tamamlanan işleri, doğrulama sonucunu ve sıradaki adımı iki planda da güncelle.
- Rol mantığını `brainova/roller/`, akışları `brainova/akislar/` altında değiştir.
  `.claude/agents/`, `.claude/commands/` ve `.codex/agents/` üretilir; elle rol mantığı ekleme.
- Katalog değişikliğinden sonra `python scripts/build_adapters.py` çalıştır.
- Kullanıcının yerel `yarismalar/<slug>/` dosyalarını ve `graphify-out/` verisini örnek veya
  test girdisi olarak kullanma. Kurgu örnekler `ornekler/`, testler geçici klasörlerde çalışır.
- Python yardımcıları 3.11+ ve standart kütüphane kullanır. Ortak çekirdek model/sağlayıcı API'sine bağlı değildir.
- İlgili değişikliklerden sonra `python -B -m unittest discover -s tests -v`,
  `python scripts/build_adapters.py --check` ve `python scripts/check_repo.py` çalıştır.
  Otomatik kontrolleri gerçek Claude/Codex oturum testi yapılmış gibi raporlama.
- Yeni araç desteği `docs/arac-destegi.md` sözleşmesine uyar. İş akışı/rol metnini araçlara
  kopyalamak yerine ortak kaynağa yönlendir. Yeni bağımlılık ancak somut ihtiyaçla eklenir.
