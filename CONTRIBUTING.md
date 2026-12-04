# Brainova'ya katkı

[English](CONTRIBUTING.en.md)

Hata düzeltmeleri, daha iyi rol/akış metinleri, kurgu örnekler, belge çevirileri ve yeni
araç bağlantıları katkı kapsamındadır. Önce küçük ve gözlenebilir bir problem tanımla.

## Kaynaklar

- `brainova/kurallar.md`: kullanıcı kontrolü ve ortak çalışma sözleşmesi.
- `brainova/formatlar.md`: çıktı metadata'sı ve dosya anlamları.
- `brainova/roller/`: rol mantığı; `brainova/akislar/`: orkestrasyon.
- `brainova/katalog.json`: rol/akış adları, açıklamaları ve Claude araç eşlemesi.
- `brainova/locales/`: dil mesajları; yeni dil için [dil rehberini](docs/en/languages.md) izle.
- `.agents/skills/brainova/`: Codex yönlendiricisi.
- `.claude/agents/`, `.claude/commands/`, `.codex/agents/`: katalogdan üretilen girişler.
- `brainova.py`: okunabilir terminal girişi; `scripts/brainova.py`: ortak durum işlemleri/JSON girişi.
- `scripts/terminal.py`: salt okunur ortam/liste kontrolleri ve metin görünümü; model yürütmez.
- `scripts/run-python.ps1`: Windows'ta mevcut Python 3.11+ kurulumunu bulan başlatıcı.
- `scripts/pixel_agents.py`: isteğe bağlı, çekirdekten ayrı Pixel Agents gözlem yardımcısı.

Yeni rol eklerken adı/açıklaması ve gerekiyorsa Claude araçlarını kataloğa ekle, ortak rol
dosyasını yaz. Hangi akışta ve hangi kullanıcı isteğiyle kullanılacağını belirt. Yeni bir rol
mevcut kullanıcıların kapsamına otomatik eklenmemeli. Yeni araç için [destek sözleşmesini](docs/arac-destegi.md) izle.

## Yerel doğrulama

Python 3.11+ gerekir; ek paket gerekmez:

```bash
python scripts/build_adapters.py
python scripts/build_adapters.py --check
python scripts/check_repo.py
python -B -m unittest discover -s tests -v
```

Windows PowerShell'de `python` yerine `.\scripts\run-python.ps1` kullanabilirsin.
Örneğin: `.\scripts\run-python.ps1 -B -m unittest discover -s tests -v`.
Belge değiştirirken Türkçe/İngilizce README ve ilgili dildeki rehberi birlikte güncelle.
Pixel Agents'ı çekirdeğin veya Codex desteğinin zorunlu parçası olarak tanıtma.

Agent girişlerini elle değiştirme; ortak kaynağı/kataloğu değiştirip üret. Rol tanımları ve
iş akışları ayrı olduğu için aynı değişikliği iki araca kopyalamak gerekmez.
Anlamlı davranış değişikliğinde ilk başlangıç, kendi fikirle giriş, kullanıcı kararını koruma,
kesinti sonrası devam etme veya etkilenen başka senaryoyu doğrula. Prompt cümlelerini birebir
karşılaştıran testler model davranışını kanıtlamaz.

PR açıklamasında problemi, yeni davranışı ve gerçekten yaptığın kontrolleri belirt. Canlı
istemci denemesi yaptıysan [uyumluluk kontrolündeki](docs/uyumluluk-kontrolu.md) formatı kullan.
Testler geçici klasörlerde çalışır; kişisel `yarismalar/` ve `graphify-out/` içeriğini kullanma.
Paylaşılabilir örnekler `ornekler/` altında kurgu olarak etiketlenmelidir.
İsteğe bağlı gerçek model denemeleri için [canlı test rehberini](docs/canli-test.md) izle;
bunlar hesap kullanımı tüketir ve CI'da çalıştırılmaz.

MIT lisansı katkılara uygulanır. Üçüncü taraf kaynakların hakları korunur;
`referans/kazanan-oruntuler.md` içindeki kaynak notu geçerlidir.
