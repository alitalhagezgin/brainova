# Değişiklik günlüğü

## Yayımlanmamış

- İlk entegrasyon commit'i GitHub CI'da Windows/macOS/Linux ve Python 3.11/3.13'ün
  altı birleşiminde geçti; temiz kopya ve PowerShell doğrulamaları ayrı kaydedildi.
- Altı aşamalı gelişim planı, görev kutuları ve oturumlar arası devam noktası iki dilde
  repoya kaydedildi; README ve agent giriş talimatlarından erişim eklendi.
- Türkçe/İngilizce README ve tanıtım metinleri terminal kullanımı, kullanıcı yönlendirmesi,
  iki araç desteği, PowerShell başlatıcısı ve isteğe bağlı Pixel Agents kapsamıyla yenilendi.
- Windows'ta `python` Microsoft Store kısayoluna gittiğinde mevcut Python 3.11+
  kurulumunu PATH/Python Launcher/uv üzerinden bulan PowerShell başlatıcısı eklendi;
  Pixel Agents ve terminal rehberleri iki dilde güncellendi.
- Claude Code için sabit sürümlü, isteğe bağlı Pixel Agents gözlem yardımcısı ve iki dilde
  rehber eklendi; yerel adres, kapalı gömülü terminal/hook modu ve mevcut ayarları koruma
  davranışı altı otomatik kontrolle sınanır. Çekirdeğe Node bağımlılığı eklenmez.
- Pixel Agents canlı kurgu pilotunda ana oturum ve iki uzman karakteri gözlendi; iki
  rapor doğrulandı. Windows kısa yol kaynaklı ilk başarısızlık ve uzun yoldan devam kaydedildi.
- Terminal ana kullanım olarak belgelendi; web arayüz prototipi ve veri paketleyicisi kaldırıldı.
- `python brainova.py` okunabilir giriş, `list`, `doctor`, `--json`/`--text` ve geçici görünüm
  dili eklendi. Eski yardımcı JSON çıktısını, onay ve tur işlemlerini korur.
- Başlangıç/terminal rehberleri iki dilde güncellendi; terminal sürekliliği ve salt okunur
  davranış için 18 yeni test eklendi.
- Claude'da kota nedeniyle kalan yedi Türkçe canlı senaryo tamamlandı; ilk iki başlangıç
  kaydı, hazır girdi ve sıralı sunum sınırları ayrı takip kaydında korundu.
- Ayrıntılı Türkçe çalışma anlatımı ve İngilizce kullanım, katkı ve mimari rehberleri eklendi.
- Türkçe/İngilizce dil paketleri, kalıcı yarışma dili, İngilizce şablon/durum mesajları ve sekiz
  İngilizce Claude komut adı eklendi; eski Türkçe komutlar ve raporlar korunur.
- Yeni raporlarda dilden bağımsız metadata ve serbestçe yerelleştirilebilen gövde kullanılır;
  eski Türkçe başlıklar da okunur. İngilizce kurgu örnek ve dil devamlılığı testleri eklendi.
- Hazır İngilizce kurgu girdilerle tek CTO raporu üreten ayrı Codex canlı kontrolü geçti;
  kapsamı ve Windows sandbox doğrulama sınırı sonuç kaydında belirtildi.
- Roller, akışlar ve çıktı sözleşmesi araçtan bağımsız `brainova/` çekirdeğine taşındı.
- Ortak katalogdan Claude Code ve Codex agent/komut girişleri üretimi eklendi.
- Codex için repo içi `brainova` skill'i ve `AGENTS.md` eklendi.
- Keşif, hazır fikir ve doğrudan sunum başlangıçları; tek kişi ve kısa kapsam desteği eklendi.
- Kullanıcı kararları, özgünlük uyarıları ve önerilen değişiklikler ayrıştırıldı.
- Boş çıktıları eleme, içerik hash'iyle güncellik, açık turu sürdürme ve tur arşivleme yardımcısı eklendi.
- Kurgu örnek, başlangıç/katkı belgeleri ve otomatik uyumluluk kontrolleri eklendi.
- Graphify ve jüri kalibrasyonu temel kurulumdan ayrıldı; eski yarışmalar otomatik taşınmaz.
- Ayrı geçici kopyalarda gerçek CLI denemeleri ve opt-in canlı test runner'ı eklendi;
  Codex'te dokuz senaryo, Claude'da kota öncesi iki senaryo doğrulandı. Kapsam/engeller belgelendi.
- Canlı testlerde kullanıcı Windows yapılandırmasını koruma, istemci hatasını başarı saymama
  ve kesilen sunumu tamamlanmış dosyayı değiştirmeden sürdürme kontrolleri eklendi.
