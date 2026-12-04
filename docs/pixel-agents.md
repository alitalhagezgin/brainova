# Pixel Agents ile isteğe bağlı görsel takip

[English](en/pixel-agents.md)

Brainova terminalde çalışmaya devam eder. [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents),
Claude Code oturumunu ve alt agent etkinliğini yerel bir piksel ofisinde gösteren üçüncü
taraf araçtır. Yarışma kurallarını, brief onayını, fikir seçimini veya tur durumunu yönetmez.
Güncel işlem durumunun kaynağı yine Brainova dosyaları ve `durum.json` kaydıdır.

Bu bağlantı isteğe bağlıdır. Normal Brainova kurulumu Node veya Pixel Agents gerektirmez.

## Desteklenen kapsam

- Bağlantı sürümü: Pixel Agents **1.6.0**, Node.js **20+**, Claude Code.
- Kaynak projede Codex desteği yol haritasındadır; bu bağlantı Codex görselleştirmez.
- Gömülü terminal kapalıdır. Claude kendi terminalinde çalışır; ofis yalnız etkinliği izler.
- Bu ilk bağlantı hook kurmadan, Claude'un kaydedilmiş JSONL oturumlarını izleyen moddur.
  “Instant Detection (Hooks)” ve “Watch All Sessions” kapalı olmalıdır.
- Alt agent karakterleri yalnız gerçekten ayrı agent olarak yürüyen işler için beklenir.
  Ana bağlamda sırayla oynanan iki rol, iki bağımsız çalışan agent sayılmaz.

Kaynaklar: [Pixel Agents README](https://github.com/pixel-agents-hq/pixel-agents#readme),
[sağlayıcı sınırı](https://github.com/pixel-agents-hq/pixel-agents/blob/main/core/src/provider.ts).
Bu kapsam bütün Pixel Agents özelliklerini kapsayan bir entegrasyon değildir.

## Kur ve aç

Windows PowerShell'de repo kökünden:

```powershell
.\scripts\run-python.ps1 scripts/pixel_agents.py install
.\scripts\run-python.ps1 scripts/pixel_agents.py watch --port 3100
```

Başlatıcı, PATH'teki gerçek Python 3.11+ kurulumlarını veya Python Launcher'ı arar;
bulamazsa kurulu `uv` üzerinden mevcut Python'u bulur. Microsoft Store kısayollarını
atlar. Python indirmez, PATH veya PowerShell izin ayarlarını değiştirmez.
Bu makinede Pixel Agents zaten kuruluysa doğrudan `watch` komutunu kullanabilirsin.

`python` komutu çalışan diğer ortamlarda:

```bash
python scripts/pixel_agents.py install
python scripts/pixel_agents.py watch --port 3100
```

`install` sabit sürümü kullanıcı araç klasörüne kurar. npm yaşam döngüsü betikleri ve
gömülü terminalin gerektirdiği isteğe bağlı yerel paketler kurulmaz. Repo içine
`node_modules`, `package.json` veya zorunlu Node bağımlılığı eklenmez. Araç zaten doğru
sürümde kuruluysa yeniden indirilmez. Otomatik sürüm yükseltme yapılmaz.

- Windows: `%LOCALAPPDATA%/Brainova/tools/pixel-agents/1.6.0/`
- Diğer ortamlar: `$XDG_DATA_HOME/Brainova/tools/pixel-agents/1.6.0/` veya
  `~/.local/share/Brainova/tools/pixel-agents/1.6.0/`

Yeni Pixel Agents kurulumunda `~/.pixel-agents/config.json` yalnız gözlem için başlangıç
tercihleriyle oluşturulur: hook, bütün oturumları izleme ve izin atlama kapalıdır.
Mevcut Pixel ayar dosyası varsa üzerine yazılmaz. Mevcut tercihler bağlantıyla uyuşmuyorsa
yardımcı nedenini bildirir; tercihleri Pixel Agents'in kendi ayarlarından değiştirmen gerekir.
Bu bağlantı Claude'un `~/.claude/settings.json` dosyasına hook/status line eklemez.

`watch`, yerel adresi terminale yazar. Adresi tarayıcıda aç; başka terminalde aynı repo
kökünden `claude` başlat ve Brainova'yı normal kullan:

```text
/fikir-degerlendir kampus-demo
Yalnız CTO ve hedef kullanıcı rollerini ayrı alt agent olarak çalıştır.
İki rapor hazır olunca dur; sentezi henüz hazırlama.
```

Bu istek zaten onaylanmış brief/rubrik ve seçilmiş kartı olan kendi çalışman içindir.
Yeni başlıyorsan önce [başlangıç akışını](baslangic.md) tamamla. Gerekli onayları Pixel
Agents üzerinden atlamak veya yeni bir role sırf karakter görmek için iş vermek gerekmez.

`Ctrl+C` gözlem sunucusunu kapatır; kendi terminalinde çalışan Claude ayrı süreçtir.
Port doluysa farklı `--port` seç veya seçeneği kaldırıp boş port kullanılmasını sağla.
Başka bir Brainova kopyasını izlemek için `watch --workspace <repo-kökü>` kullanılabilir;
yarışma alt klasörü yerine repo kökü seçilmelidir.

Windows'ta Claude ile gözlemciyi aynı gerçek repo yolundan aç. `ALITAL~1` gibi 8.3 kısa
yol adlarıyla uzun yol adlarını karıştırmak, Claude kayıtlarının farklı proje klasörlerine
yazılmasına neden olabilir. Yardımcı kendi çalışma yolunu çözümler; diğer terminalde de
uzun/tam repo yolunu kullan. Pilotun ilk başarısız denemesi bu ayrım nedeniyle kayıtta tutuldu.

## İzleme sınırları ve yerel kayıtlar

Hook kapalı mod, oturum kayıtlarından etkinlik çıkarır. Normal Claude oturum kaydı
gerekir; `--no-session-persistence` gibi kayıt kapatma seçenekleriyle bu modu doğrulanmış
saymıyoruz. Canlı kurgu pilot da Claude geçmişinde görünebilir. Algılama gecikebilir;
karakterin bekliyor görünmesi raporun Brainova tarafından geçerli sayıldığı anlamına gelmez.

```bash
python brainova.py status kampus-demo
```

PowerShell başlatıcısıyla karşılığı: `.\scripts\run-python.ps1 brainova.py status kampus-demo`.

Bu komutla gerçek kalan işi kontrol et. `PermissionRequest` ile brief/fikir onayı farklı
şeylerdir. Kullanıcı kararları terminal akışında kaydedilir. Kod/rapor karşılaştırma ve
belge okuyucu gibi ayrı bir Brainova arayüzü bu bağlantıyla geri eklenmez.

Pixel Agents kendi tercihlerini, ofis düzenini, token'ını ve gözlem durumunu
`~/.pixel-agents/` altında tutar; bu dosyalar repoya eklenmez. Terminalde yazılan `?token=`
adresi ayarlara erişim verebilir, hata kaydında paylaşma. Token'sız yerel adres “View only”
görünümünü açar. Ham oturum kayıtları da kişisel içerik taşıyabilir; paylaşılabilir test
sonucuna yalnız temizlenmiş özet eklenir.

## Doğrulama

Kurulum ve otomatik yardımcı kontrolleri gerçek görsel/model testi yerine geçmez.
Gerçek iki rollü kurgu pilotunun kapsamı [uyumluluk kaydında](uyumluluk-kontrolu.md)
ayrı belirtilir. Codex, diğer işletim sistemleri, hook modu ve bütün 18 rol bu pilotla
doğrulanmış sayılmaz. Brainova'nın ortak kuralları ve araç girişleri değiştirilmez.
