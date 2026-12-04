# Sorun giderme

Önce `python brainova.py doctor` ile yerel dosya ve CLI sürümlerini kontrol et.
Bu komut giriş, kota veya alt agent erişimini doğrulamaz; kullanım için
[terminal rehberini](terminal.md) incele.

| Durum | Yapılacak işlem |
|---|---|
| Claude Code komutları görünmüyor | Repo kökünü açtığını doğrula; yeni oturum başlat. `.claude/commands/` dosyaları repoda hazırdır. |
| Codex skill'i görünmüyor | Repo kökünde yeni oturum aç; `$brainova` veya `/skills` ile dene. Doğal dille ortak akışı okumasını da isteyebilirsin. |
| Özel agent seçimi yok | Genel alt agent'a ilgili ortak rol dosyasını ver; hiç alt agent yoksa sıralı çalışma sınırını belirt. |
| Web/PDF okunamıyor | Link veya PDF'nin okunabilir metnini paylaş. Kaynak doğrulamasının yapılmadığı belirtilmeli. |
| Python yok | Dosya araçlarıyla ortak sözleşme uygulanabilir; otomatik yardımcı/testler için Python 3.11+ gerekir. Hash hesaplanamıyorsa hash uydurulmaz. |
| Windows'ta `python` bulunamıyor veya Store açılıyor | Repo kökünden `.\scripts\run-python.ps1 brainova.py doctor` çalıştır. Başlatıcı gerçek Python/Python Launcher veya `uv` ile mevcut Python 3.11+ kurulumunu bulur; kurulum yoksa bildirir. |
| `doctor` bir aracı bulamıyor | İki araç gerekli değildir. Seçtiğin aracın aynı terminalde çalıştığını doğrula veya `--engine codex` / `--engine claude` ile onu seç. |
| `doctor` geçti ama model çalışmıyor | Giriş, kullanım kotası ve proje izinlerini seçtiğin aracın kendi oturumunda kontrol et. Ortam kontrolü bunları sınamaz. |
| `list` bir çalışma için uyarı veriyor | Klasör adı/durum kaydı veya bağlantılı klasör olabilir. Diğer çalışmalar gösterilir; hatalı kayda otomatik müdahale edilmez. |
| `$brainova` PowerShell'de çalışmıyor | Önce `codex` açıp isteği onun konuşmasına yaz. Claude komutları da Claude Code içinde kullanılır. |
| Boş şablon var ama aşama tamamlanmadı | Bu beklenen davranıştır; yalnız dolu gerçek çıktılar sayılır. |
| Brief onayı eski | Brief/rubrik değişmiştir. Güncel içeriği kullanıcıya gösterip onayı kaydet. |
| Tur girdisi değişmiş | İçeriği geri yükle veya kullanıcı kararıyla turu iptal edip yeniden başlat. |
| Moderatör bekliyor | Seçili raporlar hazırdır; değerlendiricileri yeniden çalıştırma. |
| Arşiv bekliyor | Sentez metadata'sını doğrula, `close-round` çalıştır. |
| Arşiv çakışması | Eski kopyayı değiştirme; hangi canlı dosyanın değiştiğini incele. |
| `durum.md` geride kalmış | `refresh <slug>` çalıştır; JSON kararlarını silme. |
| Eski yarışmada `durum.json` yok | Yeni kayıt biçimine otomatik geçiş yapılmaz; dosyaları incele, geçmiş kararları tahmin etme. |

Hata bildirirken araç/sürüm, işletim sistemi, çalıştırılan adım, beklenen ve gerçek davranış
yeterlidir. Kişisel yarışma klasörünü paylaşmak gerekmez. [Katkı rehberi](../CONTRIBUTING.md).
