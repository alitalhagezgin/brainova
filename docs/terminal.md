# Terminalden Brainova

[English](en/terminal.md)

Ana deneyim, repo kökünde açılmış bir Claude Code veya Codex oturumudur. Brainova bu
aracın modelini ve yeteneklerini kullanır. Ayrı web arayüzü veya Brainova hesabı gerekmez.

## Kurulum ve ilk oturum

Git, seçtiğin AI aracının çalışan kurulumu/hesabı ve yardımcı komutlar için Python 3.11+
gerekir. Python tarafında harici paket yoktur; iki AI aracını birden kurmak gerekmez.
Seçtiğin aracın erişim ve ücret koşulları geçerlidir.

```bash
git clone https://github.com/alitalhagezgin/brainova.git
cd brainova
python --version
python brainova.py doctor
```

Windows PowerShell'de `python` bulunamıyor veya Microsoft Store açılıyorsa:

```powershell
.\scripts\run-python.ps1 brainova.py doctor
```

Başlatıcı Python 3.11+ için gerçek `python`, `python3`, `py -3` ve mevcut `uv`
kurulumlarını sırayla dener. Python indirmez veya PATH/izin ayarlarını değiştirmez.
Bu rehberdeki diğer komutlarda da `python` yerine `.\scripts\run-python.ps1` yazabilirsin.
Kurulum rehberleri: [Python](https://www.python.org/downloads/),
[Codex](https://learn.chatgpt.com/docs/cli), [Claude Code](https://code.claude.com/docs/en/setup).

`doctor`, ortak kaynakları, üretilmiş girişleri, belge bağlantılarını ve CLI sürümlerini
salt okunur kontrol eder. Model çağırmaz veya hesap ayarı değiştirmez. Giriş, kalan kota,
web erişimi ve özel alt agent profillerinin kullanılabildiği bu kontrolden anlaşılmaz.
Yalnız seçtiğin aracı kontrol etmek için `doctor --engine codex` veya
`doctor --engine claude` kullan.

Ardından repo kökünde `codex` veya `claude` açıp aracın kendi giriş akışını tamamla.
Şu isteği **Codex'in konuşmasına** yaz; `$brainova` işletim sistemi komutu değildir:

```text
$brainova kampus-demo yarışmasına fikrim-var yoluyla başlayalım.
Kaynak dosyam şartname.pdf. Tek kişiyim; iki haftada toplam 8 saatim var.
Amacım küçük fiziksel denemeyle öğrenmek. Yeni uygulama geliştirmek istemiyorum.
Önce brief ve ölçütleri hazırlayıp onayıma göster.
```

Claude Code'da `/yarisma-baslat kampus-demo` yazıp aynı bilgileri paylaşabilirsin.
Kendi kaynağını ver; kurgu örnek aktif yarışman sayılmaz. Brief onayı, fikir seçimi,
değerlendirme kapsamı ve sonraki adım kullanıcıya aittir.

## Günlük komutlar

Bunlar AI oturumu açmadan işletim sistemi terminalinde çalıştırılır:

| Komut | Davranış |
|---|---|
| `python brainova.py doctor` | Yerel dosya ve CLI sürümü kontrolü |
| `python brainova.py list` | Çalışmalar ve her biri için sonraki adım |
| `python brainova.py status kampus-demo` | Seçili roller, rapor güncelliği ve kalan iş |
| `python brainova.py status kampus-demo --json` | Makine tarafından okunabilir durum |
| `python brainova.py --help` | Bütün yardımcı komutlar |

`list` ve `status` dosyalara yazmaz. Şablonlar dışarıda kalır; bağlantılı klasörler
izlenmez. Eski çalışma otomatik dönüştürülmez. Bozuk durum kaydı ayrıca bildirilirken
diğer çalışmalar gösterilir. Liste yerel çalışma adlarını içerir; paylaşmadan önce
kişisel bilgileri ayıkla.

İki rolden biri bittiyse özet `1/2` hazır ve eksik rolü gösterir. Raporlar hazırsa
yalnız moderatör, sentez hazırsa arşiv kapanışı kalabilir. Durumu görmek bu işleri
çalıştırmaz; AI oturumunda hangi adıma devam edeceğini söyle. Aynı yarışmaya aynı anda
yalnız bir araç yazsın.

## Dil, JSON ve çıkış kodları

Okunabilir çıktı yarışmanın kayıtlı dilini kullanır; `list` ve `doctor` varsayılanı
Türkçedir. `--language en` yalnız o komutun görünümünü değiştirir. Yarışmanın bundan
sonraki üretim dilini değiştirmek ayrı bir işlemdir:

```bash
python brainova.py status kampus-demo --language en
python brainova.py language kampus-demo en
```

`init ... --language en` yeni alanı İngilizce başlatır; model çağırmaz, brief onaylamaz
ve mevcut klasörün üzerine yazmaz. Alanı AI aracının oluşturması günlük kullanım için
yeterlidir; ayrıca `init` çalıştırmak gerekmez.

Kök giriş okunabilir metin, mevcut `scripts/brainova.py` JSON üretir. İkisi aynı işlemleri
kullanır. `--json` / `--text` biçimi seçer. `--root`, `--language` ve biçim seçenekleri
komuttan önce veya sonra yazılabilir. JSON anahtarları, rol/dosya adları ve JSON içindeki
`next` mesajının kayıtlı dili korunur.

Çıkış kodları: `0` komut başarılı; `1` işlem hatası, başarısız ortam kontrolü veya
listede okunamayan/atlanmış çalışma; `2` kullanım hatası. JSON işlem hataları `stderr`
üzerinde `{"error": "..."}` olarak verilir; kullanım hataları argparse yardım metnidir.
`list` kısmi sonuçlarını, `doctor` kontrol sonuçlarını `stdout` üzerinde verebilir ve
yine `1` ile çıkabilir. `status` başarısı brief onayı veya proje tamamlanması değildir.

## Destek kapsamı

Yardımcı bağımsız model yürütücüsü değildir. Agent, web ve paralellik seçtiğin
Claude Code/Codex ortamına bağlıdır. Kota engelinde tamamlanmış raporları koru; erişim
yenilendiğinde eksik işten devam et. Hesap/izin ayarları otomatik genişletilmez.
Canlı testler hesap kullanımını tüketir ve rutin kontrollerden ayrı yürütülür.

[Başlangıç](baslangic.md), [sorun giderme](sorun-giderme.md) ve
[gerçek test kaydı](uyumluluk-kontrolu.md) ayrıntıları açıklar. Yerel doğrulama Windows'ta
yapıldı. CI matrisi Windows/macOS/Linux ve Python 3.11/3.13 hedefler; matrisin tanımlı
olması her hedefte çalıştırmanın başarıyla tamamlandığını göstermez.
