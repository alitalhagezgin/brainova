# Brainova

**Türkçe** · [English](README.en.md)

**Kendi yarışmanı, kendi kararlarınla geliştir.**

Brainova; ideathon, hackathon ve inovasyon yarışmalarına hazırlanmak için terminalde
çalışan, açık kaynak bir çalışma sistemidir. Claude Code ve Codex üzerinden araştırma,
fikir üretimi, uzman değerlendirmesi ve sunum planı hazırlığı için ortak iş akışları sunar.

Belirli bir yarışmaya bağlı değildir. Repoyu kendi bilgisayarına çekip kendi kaynağın,
hedefin ve zamanınla başlayabilirsin. Tek başına veya ekiple çalışırken hangi fikrin
seçileceğini, hangi rollerin kullanılacağını ve sonraki adımı sen belirlersin.

**Claude Code + Codex · 18 uzman rol · Türkçe + İngilizce · MIT**

## Nasıl çalışır?

Claude Code veya Codex, `brainova/` altındaki ortak kuralları ve seçtiğin iş akışını okur,
gereken rolleri çalıştırır ve sonuçları yerel dosyalara yazar. Model erişimi seçtiğin
aracın kendi hesabından sağlanır; Brainova ayrıca API anahtarı istemez.

```text
Yarışma kaynağı → Brief ve ölçütler → Senin onayın → Seçtiğin çalışma yolu
```

| Başlangıç noktan | İzleyebileceğin yol |
|---|---|
| Fikrim yok | Fikir üret → karşılaştır → sen seç → geliştir |
| Fikrim var | Fikrini kaydet → seçtiğin rollerle değerlendir → önerileri incele |
| Sunuma hazırlanıyorum | Bağlamı ve kartı doğrula → sunum planı ve soru-cevap hazırla |

Kapsamı küçültebilir, daha düşük puanlı fikri seçebilir veya bir öneriyi reddedebilirsin.
Puanlar karar desteğidir; simüle kullanıcı görüşleri gerçek görüşme veya pilot yerine geçmez.

## Hızlı başlangıç

Git, **Claude Code veya Codex** kurulumu/hesabı ve terminal yardımcıları için **Python
3.11+** gerekir. Python tarafında harici paket yoktur. İki AI aracını birden kurman
gerekmez; seçtiğin aracın erişim ve ücret koşulları geçerlidir.

```bash
git clone https://github.com/alitalhagezgin/brainova.git
cd brainova
```

**Windows PowerShell:**

```powershell
.\scripts\run-python.ps1 brainova.py doctor
```

Başlatıcı gerçek Python/Python Launcher kurulumlarını, ardından `uv` ile mevcut Python'u
arar. Microsoft Store kısayollarını atlar; Python indirmez, PATH veya PowerShell izin
ayarlarını değiştirmez. Uygun Python kurulu değilse bunu bildirir.

**macOS / Linux veya çalışan Python komutu olan bir ortam:**

```bash
python3 brainova.py doctor
```

`doctor`, yerel dosyaları ve CLI sürümlerini kontrol eder. Giriş, kota ve model erişimini
seçtiğin aracın kendi oturumunda doğrula. Yalnız bir aracı denetlemek için
`--engine claude` veya `--engine codex` ekleyebilirsin.

Ardından aynı repo kökünde tercih ettiğin aracı aç:

| Araç | Terminalde aç | Aracın konuşmasına yaz |
|---|---|---|
| Claude Code | `claude` | `/yarisma-baslat kampus-demo` |
| Codex | `codex` | `$brainova kampus-demo yarışmasına başlayalım; fikrim var.` |

İlk mesajında kaynak dosyanı veya linkini, hedefini, kalan zamanını ve kişi/ekip bilgini
paylaş. Örneğin:

```text
Kaynağım şartname.pdf. Tek kişiyim; iki haftada toplam 8 saatim var.
Hedefim küçük bir fiziksel denemeyle öğrenmek. Yeni uygulama geliştirmek istemiyorum.
Önce brief ve değerlendirme ölçütlerini hazırlayıp onayıma göster.
```

`$brainova` ve slash komutları AI aracının konuşmasına yazılır; PowerShell/Bash komutları
değildir. İlk kullanım için graphify veya jüri kalibrasyonu gerekmez.

## Uzman roller ve çoklu agent kullanımı

18 rol arasında yarışma analisti, problem avcısı, analoji ustası, CTO, hedef kullanıcı,
rakip araştırmacı, moderatör ve sunum mimarı bulunur. Hepsini kullanman gerekmez. Onaylı
brief ve seçilmiş kartın hazırken şöyle bir kapsam belirleyebilirsin:

```text
Yalnız CTO ve hedef kullanıcı rollerini ayrı alt agent olarak çalıştır.
İki rapor hazır olunca dur; sentezi henüz hazırlama.
```

Ayrı bağlam ve paralellik, seçtiğin aracın yeteneklerine ve izinlerine bağlıdır. Alt agent
yoksa roller sırayla yürütülebilir; bu durumda görüşlerin bağımsızlığı daha sınırlıdır.
Brainova farklı sağlayıcı API'lerini kendi başına çalıştıran bir model sunucusu içermez.

Claude komutları: `/yarisma-baslat`, `/ekip`, `/fikir-uret`, `/fikir-ele`,
`/fikir-degerlendir`, `/sunum-hazirla`, `/durum`, isteğe bağlı `/hafiza`.
Codex'te aynı akışlar `$brainova` veya doğal dille başlatılır.

## Kaldığın yerden devam et

Claude'da `/durum kampus-demo`; Codex'te `$brainova kampus-demo için nerede kaldım?` yaz.
Kaydedilen durum, eksik rollerin, moderatörün veya arşiv kapanışının kalıp kalmadığını
gösterir. Sonraki turu başlatmayı sen seçersin.

AI oturumu açmadan yerel durumu görmek için Windows PowerShell'de:

```powershell
.\scripts\run-python.ps1 brainova.py list
.\scripts\run-python.ps1 brainova.py status kampus-demo
.\scripts\run-python.ps1 brainova.py status kampus-demo --json
```

Diğer ortamlarda `.\scripts\run-python.ps1` yerine `python3` kullan. `list` ve `status`
salt okunurdur; model çağırmaz veya onay kaydetmez. `durum.json` işlem kaydı,
`durum.md` okunabilir görünümdür. Aynı yarışmaya aynı anda yalnız bir araç yazsın.

Yeni çalışma Türkçe veya İngilizce başlatılabilir; açık dil tercihin önceliklidir.
Mevcut çalışmada “İngilizce devam et” diyebilir veya PowerShell'de
`.\scripts\run-python.ps1 brainova.py language kampus-demo en` çalıştırabilirsin.
Dil değişikliği geçmiş belgeleri otomatik çevirmez; kararları ve arşivleri korur.

## İsteğe bağlı görsel takip: Pixel Agents

[Pixel Agents](docs/pixel-agents.md), Claude Code oturumunu ve gerçek alt agent etkinliğini
tarayıcıdaki yerel bir piksel ofisinde gösterir. Brainova'nın ana kullanımı terminaldedir;
bu ek görünüm iş akışlarını veya yarışma kararlarını yönetmez.

Bağlantı **Pixel Agents 1.6.0** sürümünü kullanır ve ayrıca **Node.js 20+** gerektirir.
Normal Brainova kullanımı Node veya Pixel Agents gerektirmez. Windows PowerShell'de:

```powershell
.\scripts\run-python.ps1 scripts/pixel_agents.py install
.\scripts\run-python.ps1 scripts/pixel_agents.py watch --port 3100
```

Terminalde çıkan yerel adresi tarayıcıda aç; Claude'u başka terminalde aynı repo kökünden
başlat. Kurulum repo dışında kullanıcı araç klasörüne yapılır. Bu bağlantıda gömülü
terminal, hook ve bütün oturumları izleme kapalıdır; kayıtlı Claude oturumları izlenir.
**Codex etkinliği bu bağlantıda görselleştirilmez.** Ayrıntılar [Pixel Agents rehberinde](docs/pixel-agents.md).

## Dosyalar ve gizlilik

| Konum | İçerik |
|---|---|
| `brainova/` | Ortak kurallar, roller, akışlar, dil paketleri ve çıktı biçimleri |
| `.claude/`, `.codex/`, `.agents/` | Claude Code ve Codex girişleri |
| `brainova.py`, `scripts/` | Yerel durum, doğrulama ve isteğe bağlı araç yardımcıları |
| `yarismalar/<slug>/` | Kendi kaynakların, hedeflerin, kararların ve çıktılar |
| `yarismalar/_sablon/`, `ornekler/` | Paylaşılan başlangıç belgeleri ve kurgu örnekler |
| `docs/` | Kullanım, katkı ve doğrulama rehberleri |

Kişisel yarışmalar ve türetilmiş grafikler varsayılan olarak Git'e girmez. Ayrı yedek al;
Git özel çalışmalarını yedeklemez. AI aracının okuduğu içerik seçtiğin serviste işlenebilir.
Pixel Agents'ın yerel ayarları ve oturum erişim token'ları da repoya eklenmez.

## Rehberler

- [Gelişim planı ve kaldığımız yer](docs/gelisim-plani.md)
- [İlk yarışman ve karar örnekleri](docs/baslangic.md)
- [Terminal komutları, kurulum ve ortam kontrolü](docs/terminal.md)
- [Pixel Agents ile görsel takip](docs/pixel-agents.md)
- [Sistem nasıl çalışır?](docs/nasil-calisir.md)
- [Türkçe ve İngilizce kullanım](docs/diller.md)
- [Tamamlanmış Türkçe kurgu örnek](ornekler/kampus-paylasim/README.md) · [İngilizce örnek](ornekler/campus-sharing-en/README.md)
- [Araç desteği ve başka araç ekleme](docs/arac-destegi.md)
- [İleri kullanım: kalibrasyon ve graphify](docs/ileri-kullanim.md)
- [Sorun giderme](docs/sorun-giderme.md) · [Veri ve paylaşım](docs/veri-ve-paylasim.md)

## Destek ve katkı

Otomatik kontroller ortak girişleri, dosya biçimlerini ve durum devamlılığını denetler.
Windows'ta seçilmiş Türkçe Claude/Codex senaryoları, dar kapsamlı İngilizce Codex denemesi
ve iki rollü Claude/Pixel Agents pilotu ayrıca yürütüldü. Kapsam ve sınırlar
[gerçek test kaydında](docs/uyumluluk-kontrolu.md) bulunur; bütün roller ve platformlar
canlı doğrulanmış sayılmaz.

Rol/akış iyileştirmeleri, hata düzeltmeleri, çeviriler, kurgu örnekler ve yeni araç
bağlantıları için [katkı rehberini](CONTRIBUTING.md) incele.
[Değişiklik günlüğü](CHANGELOG.md) yapılan çalışmaları listeler.

[MIT](LICENSE). [Kazanan örüntüler referansı](referans/kazanan-oruntuler.md), Ved Thakar'ın
“The Hackathon Winners Playbook” çalışmasından özet ve uyarlamadır; özgün çalışmanın hakları
sahibine aittir. Referanslar resmi şartların veya kullanıcı hedefinin önüne geçmez.
