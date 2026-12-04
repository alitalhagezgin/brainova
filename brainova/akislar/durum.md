# Durum ve kalan iş

Bu akış rol çalıştırmaz, araştırma veya üretim başlatmaz.

- Slug yoksa `yarismalar/` altındaki `_` ile başlayan klasörler hariç yarışmaları listele.
  `ornekler/` aktif çalışma değildir. Yarışma yoksa başlangıç yolunu göster.
- Slug varsa `python scripts/brainova.py status <slug>` çalıştır. Bu komut salt okunurdur.
  Python yoksa `durum.json` ve gerçek dosyaları aynı sözleşmeyle karşılaştır.
- Girdi değişikliği, açık tur, seçili eksik roller, yalnız moderatör bekleyen tur, yalnız
  arşiv bekleyen tur ve eski sunumu ayrı göster. Eksik/tahmini bilgiyi onay sayma.
- `durum.md` JSON'dan geri kaldıysa `refresh <slug>` ile görünümü yenile. Kullanıcının
  kararlarını silme ve dosya varlığından onay üretme. Eski yarışmada JSON yoksa bunu bildir;
  otomatik taşıma yapma, mevcut dosyalardan yalnız gözlenebilen durumu anlat.
- Fikir sayısını yalnız aktif dosyalardan, rapor güncelliğini girdi adı + hash'ten çıkar.
  Dosya değiştirilme zamanı kanıt değildir. Grafiği durum kaynağı olarak kullanma.
- Kullanıcıya kısa bir durum tablosu ve tek net sonraki adım ver. Durum sorması o adımı
  çalıştırma yetkisi değildir.
