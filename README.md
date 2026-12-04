# Brainova

**Yarışma şartnamesinden jüri önündeki sunuma: çok-agent'lı bir fikir üretme, eleme, geliştirme
ve sunum hazırlama motoru.**

Brainova; ideathon, hackathon ve inovasyon kampları için Claude Code üzerinde çalışan 18 uzman
agent'tan oluşur. Şartnameyi okur ve jürinin nasıl düşündüğünü çıkarır. Ekibini tanır, beş farklı
bakış açısından onlarca fikir üretir ve bunları jüri gözüyle puanlar. Seçtiğin fikri yedi farklı
rolün stres testinden geçirerek her turda daha güçlü bir versiyona taşır. Sonunda da sahneye
çıkacağın sunumu, demoyu ve soru-cevap provasını hazırlar.

> Brainova hiçbir yarışmaya başvurmaz ve hiçbir yarışmayı yürütmez. Fikir üretir, değerlendirir
> ve sunuma hazırlar. **Her aşamada son kararı sen verirsin.**

---

## İçindekiler

1. [Neden Brainova?](#neden-brainova)
2. [Kurulum](#kurulum)
3. [Hızlı başlangıç](#hızlı-başlangıç)
4. [Hattın genel görünümü](#hattın-genel-görünümü)
5. [Aşama aşama ne olur?](#aşama-aşama-ne-olur)
6. [Ekip bağlamı](#ekip-bağlamı)
7. [Hafıza: durum.md ve graphify](#hafıza-durummd-ve-graphify)
8. [Agent kadrosu](#agent-kadrosu)
9. [Komutlar](#komutlar)
10. [Klasör yapısı](#klasör-yapısı)
11. [Fikir kartı ve değerlendirme şablonu](#fikir-kartı-ve-değerlendirme-şablonu)
12. [Kazanan örüntüler referansı](#kazanan-örüntüler-referansı)
13. [Tasarım ilkeleri](#tasarım-ilkeleri)
14. [İpuçları ve sık sorulanlar](#ipuçları-ve-sık-sorulanlar)
15. [Bilinen sınırlar](#bilinen-sınırlar)
16. [Yol haritası](#yol-haritası)
17. [Lisans](#lisans)

---

## Neden Brainova?

Yarışmalarda takımların çoğu aynı hatayı yapar: ilk akla gelen fikre aşık olur, onu kimsenin
sorgulamadığı bir sunuma çevirir ve jüri karşısında ilk zor soruda dağılır. Brainova bu noktaları
ayrı ayrı hedefler:

| Sorun | Brainova'nın cevabı |
|---|---|
| İlk fikre takılmak, herkesin aklına gelen fikri üretmek | Brief'te **5 klişe fikir** önceden listelenir ve yasaklanır. 5 farklı yöntemle bağımsız fikir üretilir, sonra çapraz bir **hibrit** turu yapılır. |
| Jürinin neye puan verdiğini bilmemek | Şartnameden **rubrik** çıkarılır. Tüm puanlama bu rubriğe göre yapılır. |
| Ekibin yapamayacağı ya da herkesin yapabileceği fikirler | Her yarışmanın başında sorulan **ekip bağlamı** ile fikirler ekibin **haksız avantajlarına** dayanır. CTO, MVP'yi ekibin gerçek beceri matrisine göre planlar. |
| Fikrin zayıf yanlarını sahnede öğrenmek | 7 rol paralel değerlendirme yapar. Şeytanın avukatı övgü yapmaz. Moderatör çelişkileri çözüp yeni sürüm yazar. |
| Kağıtta iyi, sahnede sıkıcı fikirler | 606 kazanan projeden çıkarılan örüntülerle **tek cümle**, **demo anı** ve **kazanma yolu** kontrolü yapılır. |
| Soru-cevapta dağılmak | Değerlendirme raporlarından bir **jüri soru bankası** ve **öldürücü 5 soru** hazırlanır. Cevaplar kanıta dayanır. |
| Uzun süren işlerde nerede kalındığını kaybetmek | Her yarışmada bir **durum.md** dosyası, tüm projede bir **graphify** bilgi grafiği tutulur. |

---

## Kurulum

### 1. Gerekenler

| Araç | Ne için | Zorunlu mu? |
|---|---|---|
| [Claude Code](https://claude.com/claude-code) (terminal, masaüstü uygulaması veya VS Code eklentisi) | Tüm agent'ları ve komutları çalıştırır | Evet |
| Git | Repoyu indirmek ve güncellemek | Evet |
| [uv](https://docs.astral.sh/uv/) | graphify'ı kurmak (Python'u kendisi getirir) | Sadece bilgi grafiği için |

Web araştırması yapan agent'lar (yarisma-analisti, problem-avcisi, rakip-arastirmaci vb.) Claude
Code'un kendi web arama araçlarını kullanır. Ayrı bir API anahtarı gerekmez.

### 2. Repoyu indir ve aç

```bash
git clone https://github.com/alitalhagezgin/brainova.git
cd brainova
claude
```

Agent'lar (`.claude/agents/`) ve komutlar (`.claude/commands/`) proje açıldığında otomatik
tanınır. Kurulumu doğrulamak için Claude Code içinde `/durum` yaz: "Henüz yarışma
yok…" cevabı gelmeli. `/agents` ile 18 agent'ın listelendiğini de görebilirsin.

### 3. (İsteğe bağlı) Bilgi grafiği: graphify

`/hafiza` komutu ve projeler arası sorular için gereklidir. Brainova'nın geri kalanı graphify
olmadan da tam çalışır.

```bash
uv tool install graphifyy          # paket adı çift "y" ile
graphify install                   # graphify skill'ini Claude Code'a ekler
                                   # Windows'ta: graphify install --platform windows
```

Sonra Claude Code içinde `/hafiza guncelle` çalıştır. İlk çalıştırma tüm dosyaları okur ve token
harcar; sonrakiler sadece değişen dosyaları işler. Grafik `graphify-out/` altına yazılır, bu klasör
git'e girmez: herkes kendi grafiğini üretir. Grafik her güncellemeden sonra
`.claude/graf/birlestir.py` ile temizlenir (aynı agent'ın tekrarlanan düğümleri birleştirilir);
bunu `/hafiza` kendisi yapar.

### 4. Gizlilik: ne paylaşılır, ne paylaşılmaz

`.gitignore` yarışma çalışmalarını repoya sokmaz:

- `yarismalar/` altında **sadece `_sablon/`** paylaşılır. Senin yarışma klasörlerin (fikirler,
  değerlendirmeler, `00-ekip.md` içindeki kişisel bilgiler) yerelde kalır.
- `graphify-out/` ve `.claude/graf/topluluk-adlari.json` yarışma içeriği taşıyabildiği için
  paylaşılmaz.

Bu repoyu fork'layıp kendi çalışmalarını da yayınlamak istersen bu satırları bilerek değiştir.

---

## Hızlı başlangıç

Kurulumu yaptıysan (bkz. [Kurulum](#kurulum)) ilk yarışmayı şöyle başlatırsın:

```text
1. /yarisma-baslat <slug>         → klasör oluşur; şartnameyi 00-kaynak/ içine koy
2. /yarisma-baslat <slug>         → brief + rubrik, ONAYIN beklenir                      ⏸
3.   (aynı komut devam eder)      → ekip mülakatı: kadro, beceriler, avantajlar, risk iştahı
                                    (önceki bir yarışmanın ekibinden başlanabilir)
4. /fikir-uret <slug>             → 5 üretici + 5 hibrit = ~50-60 fikir
5. /fikir-ele <slug>              → havuz (≤20) + puanlama, SEÇİMİN beklenir              ⏸
6. /fikir-degerlendir <slug>      → 7 değerlendirici + moderatör → 07-sentez-v1.md
   /fikir-degerlendir <slug>      → (gerekirse) v2, v3 ...
7. /sunum-hazirla <slug>          → sunum planı + demo senaryosu + soru-cevap provası

Her zaman:  /durum [slug]          → nerede kaldım, sıradaki adım ne?
            /hafiza guncelle       → bilgi grafiğini güncelle
            /hafiza "soru"         → geçmiş yarışmalara soru sor
```

`<slug>`, yarışmanın kısa klasör adıdır: `teknofest-2026` gibi. Türkçe karakter ve boşluk
kullanma.

⏸ işaretli yerlerde sistem **durur**. Onay ya da seçim vermeden bir sonraki aşamaya geçmez.

---

## Hattın genel görünümü

```text
                  ┌──────────────────────────────┐
  00-kaynak/  ──► │ AŞAMA 0 · yarisma-analisti   │ ──► 01-brief.md + 01-rubrik.md
  (şartname)      └──────────────────────────────┘          │
                   geçmiş projeler → kör jüri puanlaması → 01-kalibrasyon.md
                                                ⏸ brief + ağırlık onayı
                                                            ▼
                                         ekip mülakatı → 00-ekip.md
                  ┌──────────────────────────────┐          │
                  │ AŞAMA 1 · 5 üretici (paralel)│ ──► 02-fikirler/<agent>.md
                  │ PA · TK · AU · İM · JK       │
                  ├──────────────────────────────┤
                  │ HİBRİT MODU (paralel)        │ ──► 02-fikirler/hibrit-<agent>.md
                  └──────────────────────────────┘          │
                  ┌──────────────────────────────┐          ▼
                  │ AŞAMA 2 · kurator            │ ──► 03-havuz.md   (≤ 20 fikir, H-NN)
                  │          juri-simulatoru     │ ──► 04-puanlama.md
                  └──────────────────────────────┘          │
                                                ⏸ seçim → 05-secim.md
                  ┌──────────────────────────────┐          ▼
                  │ AŞAMA 3 · 7 değerlendirici   │ ──► 06-degerlendirme/<rol>.md
                  │  (paralel, tam veya kısmi)   │
                  ├──────────────────────────────┤
                  │ moderator (sentez)           │ ──► 07-sentez-v<N>.md
                  └──────────────────────────────┘          │
                                 "Bir tur daha?" ── Evet ──► (Aşama 3, v<N+1>)
                                                            │ Hayır
                  ┌──────────────────────────────┐          ▼
                  │ AŞAMA 4 · sunum-mimari       │ ──► 08-sunum/sunum-plani.md
                  │          soru-cevap-kocu     │ ──► 08-sunum/soru-cevap.md
                  └──────────────────────────────┘
                                                            │
                                                    Prova → Sahne

  Her adımda:  durum.md güncellenir  ·  /hafiza ile graphify grafiği güncellenebilir
```

---

## Aşama aşama ne olur?

### Aşama 0: Yarışmayı anlamak (`/yarisma-baslat`)

`yarisma-analisti` şartnameyi okur. Düzenleyen kurumu, sponsorları ve geçmiş kazananları webde
araştırır. İki dosya yazar:

**`01-brief.md`**
- Özet, tema ve alt temalar
- **Yarışma tipi:** hackathon, ideathon, inovasyon kampı ya da karma
- Teslim formatı ve takvim
- **Düzenleyenin gizli gündemi:** kurum bu yarışmayı neden yapıyor (çıkarım olduğu belirtilir)
- Geçmiş kazanan örüntüleri, link'li ya da "bulunamadı"
- **Ödül haritası:** ana ve özel ödüller ile önerilen 1-2 hedef ödül
- **Demo beklentisi:** jüri neyi canlı görmek ister
- Kırmızı çizgiler
- **Herkesin aklına gelecek 5 klişe fikir.** Üreticiler bunlardan kaçınır.
- Açık sorular

**`01-rubrik.md`:** `Kriter | Ağırlık % | Kaynak | 1 puan nasıl görünür | 5 puan nasıl görünür`.
Ağırlıkların toplamı %100'dür.

**Jüri kalibrasyonu.** Analist geçmiş edisyonların projelerini (kazananlar ve mümkünse
kazanmayanlar) isim ve derece olmadan kör kartlara yazar (`01-kalibrasyon-seti.md`), cevap
anahtarını ayrı tutar. Jüri simülatörü bu kartları brief'i görmeden, puanlar oynadığı için 3 kez
paralel puanlar; ortalama kullanılır, çalıştırmalar arası aralık raporlanır. Ana konuşma
sonucu gerçek dereceyle karşılaştırır ve `01-kalibrasyon.md`'yi yazar:
- **Çift doğruluğu:** Aynı edisyonda daha iyi derece alan proje daha yüksek puan almış mı?
  ✅ ≥%75 · 🟡 %50-75 · ❌ <%50 · ⚪ yetersiz veri
- **Kriter teşhisi:** Gerçek kazananları hangi kriter ayırıyor, hangisi ters çalışıyor?
- **Ağırlık önerisi:** Sadece tahmini ağırlıklar, kriter başına en fazla ±10 puan. Brief
  onayında sorulur, onaylanmadan rubrik değişmez.
- **Sapma notu:** Simülatörün sistematik hatası, fikir puanlamasında ona hatırlatılır.

Geçmiş edisyon yoksa kalibrasyon atlanır. Veri az olduğunda sonuç kesin hüküm değil, uyarıdır.

> **Bu adımı ciddiye al.** Hattın geri kalanı bu iki dosyaya dayanır. Açık soruları cevaplayıp
> brief'i güncelletmek, en az zaman alıp en çok getiri sağlayan adımdır.

### Ekip mülakatı (`/yarisma-baslat` devamı)

Brief onaylanınca `/yarisma-baslat` ekibi sorar: kimler katılıyor, beceriler, zaman, bu temaya
özel haksız avantajlar, çıkar çatışması kontrolü, hedef ve risk iştahı. Cevaplar `00-ekip.md`'ye
yazılır. Ayrıntılar için [Ekip bağlamı](#ekip-bağlamı) bölümüne bak.

### Aşama 1: Fikir üretimi (`/fikir-uret`)

Beş üretici birbirinin çıktısını **görmeden**, paralel çalışır. Her biri 6-8 fikir üretir.

| Üretici | Önek | Bakış açısı |
|---|---|---|
| `problem-avcisi` | PA | Design thinking: paydaşların acılarını web kanıtıyla bulur ve **sıklık × şiddet** ile sıralar. Her fikir tek bir acıyı çözer. |
| `teknoloji-kasifi` | TK | Teknoloji radarı: **olgun ama bu alanda az kullanılan** teknolojiler. |
| `analoji-ustasi` | AU | Problemi soyutlar, birbirinden uzak 6 sektörden çözüm mekanizması taşır. |
| `is-modeli-mimari` | İM | Kim öder, ne kadar öder, pilot yapılabilir mi? Birim ekonomiyle başlar. |
| `joker` | JK | Tersine çevirme, varsayım kırma, uç ölçek, yasak kaldırma, rol değiştirme, absürt kombinasyon. **Ekip dosyasını bilerek okumaz.** |

Ardından aynı beş agent **HİBRİT MODU**'nda tekrar çalışır. Bu kez diğerlerinin dosyalarını okur
ve kaynak ID'leri belirterek 2-3 hibrit fikir üretir. Mümkünse iki farklı kazanan örüntüyü
birleştirir. Toplamda 10 dosya oluşur.

### Aşama 2: Eleme ve puanlama (`/fikir-ele`)

- **`kurator`** benzer fikirleri birleştirir ve en fazla **20 fikirlik** havuzu `H-NN`
  ID'leriyle yazar. Her kartta kaynak ID'ler korunur. Havuzda risk iştahından bağımsız olarak
  en az 3 cesur ve 3 güvenli fikir bırakır. Elenen her fikir tek cümlelik gerekçesiyle
  listelenir.
- **`juri-simulatoru`** her fikri her rubrik kriterine göre 1-5 arası, gerekçeli puanlar. Kibar
  değildir. Ayrıca bir **kazanan örüntü ve ekip uyumu** tablosu çıkarır ve "kağıtta güçlü,
  sahnede zayıf" fikirleri işaretler.
- İlk 5 fikir sana gösterilir. **Seçimin** ve notların `05-secim.md`'ye yazılır.

### Aşama 3: Stres testi ve sentez (`/fikir-degerlendir`)

Yedi değerlendirici paralel çalışır ve hepsi aynı sabit şablonla rapor yazar. Her raporun ilk
satırında **hangi sürümü değerlendirdiği** yazar.

| Değerlendirici | Sorduğu soru |
|---|---|
| `juri-uyesi` | Bu jüri bunu finale alır mı? Sunumda hangi zor soruları sorar? (5 saniye, tek cümle ve demo anı testleri) |
| `hedef-kullanici` | Bir persona olarak birinci ağızdan: Kullanır mıyım? Ne öderim? Neyi bırakırım? |
| `yatirimci` | Pazar büyüklüğü (TAM/SAM/SOM, web verisiyle), ölçeklenme, savunulabilirlik. **Neden tam olarak bu ekip?** |
| `cto` | Fizibilite, mimari, **ekibin beceri matrisine göre** iş paketi ve sorumlu atanmış MVP planı, kör noktalar. |
| `rakip-arastirmaci` | Benzer ürün, girişim ve patent tablosu (link'li). Fark nerede? |
| `seytanin-avukati` | Pre-mortem, gizli varsayımlar, en kötü senaryo. **Övgü yasak.** |
| `regulasyon-etik` | KVKK, sektör regülasyonu, etik ve erişilebilirlik. |

Ardından **`moderator`** yedi raporu okur ve şunları yazar:
- Ortak görüşler ve çelişkiler tablosu
- Her kritik soruna somut bir çözüm
- **Güncellenmiş fikir kartı** ve değişiklik listesi
- Kalan riskler
- Kazanan örüntü kontrolü
- Adım adım demo senaryosu
- 1 dakikalık pitch
- **"Bir tur daha gerekli mi?"** sorusunun cevabı

**Kısmi tur ve kaldığı yerden devam:**
- `/fikir-degerlendir <slug> cto,juri-uyesi` ile yalnızca seçilen roller yeniden çalışır.
- Bir tur yarıda kalırsa komut bunu `durum.md`'den ve raporlardaki sürüm satırlarından algılar.
  Sana "sadece eksikleri tamamla / tam tur / doğrudan sentez" seçeneklerini sunar.
- Moderatör eski sürüme ait raporları ayırt eder. Bunları ortalamaya katmaz, sadece içindeki
  sorunların hâlâ geçerli olup olmadığını kontrol eder.

### Aşama 4: Sunum hazırlığı (`/sunum-hazirla`)

İki agent son sentez üzerinden paralel çalışır:

**`sunum-mimari` → `08-sunum/sunum-plani.md`**
1. Sunum çerçevesi: süre, jüri, hedef ödül, ana mesaj, jürinin aklında kalacak 3 şey
2. Hikâye omurgası: kanca, problem, çözüm, **demo anı**, kanıt, etki, neden biz, kapanış
3. **Slayt slayt plan.** Başlıklar iddia cümlesidir. Toplam süre, verilen sürenin %90'ını
   geçmez.
4. **Demo senaryosu:** saniye saniye akış, gerçek ve mock ayrımı, **B planı**, kurulum
   kontrol listesi
5. Konuşmacı adıyla tam konuşma metni
6. **Rubrik kapsama matrisi:** hangi kriter hangi slaytta karşılanıyor, hangisi açıkta kalıyor
7. Üretilecek materyaller
8. Ekibin zaman bütçesine göre **hazırlık ve 3 prova takvimi**
9. Sahne öncesi kontrol listesi
10. Zayıf noktalar: sunumda mı ele alınacak, soru-cevaba mı bırakılacak

**`soru-cevap-kocu` → `08-sunum/soru-cevap.md`**
1. Jüri profili ve soru eğilimi
2. **20-30 soruluk soru bankası:** 8 kategori, olasılık, zorluk, 30 saniyelik kanıtlı cevap,
   cevaplayacak kişi, yedek slayt
3. **Öldürücü 5 soru:** sorunun altındaki asıl endişe, güçlü cevap, söylenmemesi gerekenler,
   takip sorusu
4. Bilinmeyen sorular için "dürüst + plan" stratejisi
5. Yedek slayt listesi
6. Stres provası senaryosu

Komut son olarak iki dosyayı çapraz kontrol eder. Soru-cevabın istediği yedek slaytlar
materyal listesinde yoksa ya da sunumun soru-cevaba bıraktığı zayıf noktalar soru bankasında
yoksa bunları sana bildirir.

---

## Ekip bağlamı

Brainova'da **kalıcı ekip profili yoktur.** Sistemi farklı ekipler kullanabilsin ve aynı ekip
yarışmadan yarışmaya değişebilsin diye ekip **her yarışmanın başında** yeniden sorulur ve
`yarismalar/<slug>/00-ekip.md`'ye yazılır. Bu dosya tek başına yeterlidir.

- **Ne zaman:** `/yarisma-baslat` brief onayından hemen sonra mülakatı kendisi başlatır.
  Sonradan güncellemek için `/ekip <slug>`.
- **Tekrar kullanım:** Daha önce dolu bir `00-ekip.md` varsa mülakat oradan başlamayı önerir.
  Kimlik, kadro, beceriler ve kaynaklar kopyalanır, sadece farklar sorulur. Zaman, haksız
  avantajlar ve hedef her yarışmada sıfırdan sorulur.

**Dosyanın bölümleri:**
1. Ekip kimliği
2. **Kadro:** üye kartları (rol, uzmanlık, en güçlü 3 beceri, zayıf alanlar, sunum rahatlığı,
   ayrılabilecek süre, ağ), sunumu ve demoyu kim yapacak
3. **Beceri matrisi:** 0-5 arası seviye ve otomatik çıkarılan **kör noktalar**
4. Zaman bütçesi
5. Kaynaklar: donanım, API kredisi, veri ve KVKK durumu, mekân, bütçe, hazır kod
6. **Haksız avantajlar** (bu temaya göre) ve **çıkar çatışması kontrolü**
7. Hedef, **risk iştahı** (🛡 güvenli / ⚖ dengeli / 🚀 cesur), kısıtlar, IP tercihi

**Kim nasıl kullanır?**

| Agent | Ekip bilgisini nasıl kullanır |
|---|---|
| 4 üretici (PA, TK, AU, İM) | Haksız avantajları fikrin **"Ekip avantajı"** satırına işler. Fikirleri ekibin bugünkü becerileriyle **sınırlamaz.** |
| joker | **Okumaz.** En sıra dışı fikirler ekip kısıtlarıyla baştan budanmasın diye. |
| kurator | Avantajı en güçlü hale getirir. Risk iştahına bakar ama havuzu tek tipe indirgemez. |
| juri-simulatoru | Fikirlere **ekip uyumu** puanı (1-5) verir. |
| cto | MVP iş paketlerini üyelere atar, kör noktalara düşen işleri işaretler. |
| yatirimci | "Neden tam olarak bu ekip?" (founder-market fit) sorusunu sorar. |
| moderator, sunum-mimari, soru-cevap-kocu | Çözümleri kapasiteye göre ayarlar, konuşmacıları atar, prova takvimi çıkarır. |

**Gizlilik:** Ekip dosyaları kişisel bilgi içerir. Agent'lar bu bilgileri web aramalarına
veya dış servislere koymaz. Bilinmeyen alanlar "—" olarak kalır, agent'lar boşlukları uydurmayla
doldurmaz.

---

## Hafıza: durum.md ve graphify

Brainova üç katmanlı hafıza kullanır. Katmanlar çelişirse **üstteki geçerlidir**:

| Katman | Ne tutar | Güvenilirlik | Araç |
|---|---|---|---|
| **1. Dosyalar + `durum.md`** | Kesin durum: hangi aşama bitti, hangi tur yarım, hangi rol hangi sürümü okudu, kullanıcı kararları | Kesin, tek doğruluk kaynağı | Her komut otomatik günceller. `/durum` doğrular ve onarır. |
| **2. graphify bilgi grafiği** | Tüm projenin kavram ve ilişki haritası: fikirler, riskler, örüntüler, yarışmalar arası bağlar | Türetilmiş. Çıkarım (INFERRED) içerebilir, son güncellemeye kadar günceldir. | `/hafiza guncelle` ve `/hafiza "soru"` |
| **3. Claude oturum hafızası** | Kullanıcı tercihleri, sisteme dair kararlar | Bağlam | Otomatik |

**Neden ikisi birden?** graphify, "geçmiş yarışmalarda benzer bir riske takılan fikir var mı?"
gibi **projeler arası** sorularda güçlüdür. Ancak bir anlık görüntüdür ve kısmen çıkarıma
dayanır. "4. turda CTO hangi sürümü okudu?" gibi kesin bir soruya güvenilir cevap veremez.
`durum.md` bu kesinliği sağlar, graphify da tüm projeyi kapsayan bir harita sunar. Yarışma sayısı
arttıkça ve yarışmalardan öğrenme aşaması eklendikçe graphify katmanının değeri de artacak.

**`durum.md` örneği:**

```markdown
| # | Aşama              | Durum | Not              |
|---|--------------------|-------|------------------|
| 0 | Brief + rubrik     | ✅    |                  |
| E | Ekip bağlamı       | ✅    | risk: ⚖ dengeli  |
| 1 | Fikir üretimi      | ✅    | 54 fikir         |
| 2 | Eleme + seçim      | ✅    | Seçilen: H-08    |
| 3 | Değerlendirme      | 🔄    | Son sürüm: v3    |
| 4 | Sunum planı        | ⬜    |                  |

Aktif tur: v3 kartı → hedef v4
| Rol              | Sürüm | Durum |
| seytanin-avukati | v3    | ✅    |
| cto              | v2    | ⬜ eski |
...
Sıradaki adım: /fikir-degerlendir <slug> cto,juri-uyesi,hedef-kullanici,...
```

---

## Agent kadrosu

| # | Agent | Aşama | Web | Ekip dosyası | Okuduğu dosyalar |
|---|---|---|---|---|---|
| 1 | yarisma-analisti | 0 | ✓ | — | 00-kaynak/ |
| 2 | problem-avcisi | 1 | ✓ | ✓ | brief, rubrik, referans (hibritte: diğer üreticiler) |
| 3 | teknoloji-kasifi | 1 | ✓ | ✓ | 〃 |
| 4 | analoji-ustasi | 1 | — | ✓ | 〃 |
| 5 | is-modeli-mimari | 1 | ✓ | ✓ | 〃 |
| 6 | joker | 1 | — | **✗** | 〃 |
| 7 | kurator | 2 | — | ✓ | 02-fikirler/ |
| 8 | juri-simulatoru | 2 | — | ✓ | rubrik, havuz, referans |
| 9 | juri-uyesi | 3 | — | — | brief, rubrik, seçim/son sentez, referans |
| 10 | hedef-kullanici | 3 | — | — | brief, seçim/son sentez |
| 11 | yatirimci | 3 | ✓ | ✓ | 〃 |
| 12 | cto | 3 | — | ✓ | 〃 |
| 13 | rakip-arastirmaci | 3 | ✓ | — | 〃 |
| 14 | seytanin-avukati | 3 | — | — | 〃 |
| 15 | regulasyon-etik | 3 | ✓ | — | 〃 |
| 16 | moderator | 3 (sentez) | — | ✓ | hepsi + 06-degerlendirme/ + önceki sentez |
| 17 | sunum-mimari | 4 | — | ✓ | brief, rubrik, son sentez, referans |
| 18 | soru-cevap-kocu | 4 | — | ✓ | brief, rubrik, son sentez, 06-degerlendirme/ |

Agent tanımları: [.claude/agents/](.claude/agents/) · Komutlar: [.claude/commands/](.claude/commands/)

---

## Komutlar

| Komut | Ne yapar | Durma noktası |
|---|---|---|
| `/yarisma-baslat <slug>` | Klasörü şablondan oluşturur, brief + rubrik üretir, onaydan sonra ekibi sorar | ⏸ brief onayı · ekip mülakatı |
| `/ekip <slug>` | Yarışmanın ekibini oluşturur veya bölüm bölüm günceller (önceki bir yarışmanın ekibinden başlanabilir) | Her blokta cevap beklenir |
| `/fikir-uret <slug>` | 5 üretici + 5 hibrit | Ekip tanımlı değilse sorar |
| `/fikir-ele <slug>` | Havuz + puanlama | ⏸ fikir seçimi |
| `/fikir-degerlendir <slug> [roller]` | 7 (veya seçilen) değerlendirici + moderatör | Yarım tur varsa nasıl devam edileceğini sorar |
| `/sunum-hazirla <slug>` | Sunum planı + soru-cevap provası | Moderatör "bir tur daha" dediyse onay ister |
| `/durum [slug]` | Genel bakış ya da tek yarışmanın doğrulanması ve onarımı | — |
| `/hafiza guncelle` | graphify bilgi grafiğini oluşturur veya artımlı günceller | — |
| `/hafiza "soru"` | Bilgi grafiğine soru sorar | — |

---

## Klasör yapısı

```text
brainova/
├── CLAUDE.md                  ← agent'ların uyduğu kurallar ve şablonlar (tek doğruluk kaynağı)
├── README.md                  ← bu dosya
├── LICENSE                    ← MIT
├── referans/
│   └── kazanan-oruntuler.md   ← 606 kazanan projeden çıkarılmış örüntüler + kontrol listesi
├── graphify-out/              ← bilgi grafiği (/hafiza ile üretilir; türetilmiş veri)
├── .claude/
│   ├── agents/                ← 18 agent tanımı
│   ├── commands/              ← 8 slash komutu
│   └── graf/                  ← graf birleştirme kuralı (birlestir.py + takma-adlar.json; /hafiza çalıştırır)
└── yarismalar/
    ├── _sablon/               ← yeni yarışma için boş iskelet
    └── <slug>/
        ├── durum.md               aşama / tur durumu
        ├── 00-kaynak/             şartname ve ekler (sen koyarsın)
        ├── 00-ekip.md             bu yarışmanın ekibi (her yarışmada yeniden sorulur)
        ├── 01-brief.md            yarışma analizi
        ├── 01-rubrik.md           puanlama rubriği
        ├── 01-kalibrasyon*.md     kalibrasyon seti, cevap anahtarı, kör puanlar, rapor
        ├── 02-fikirler/           <agent>.md + hibrit-<agent>.md (10 dosya)
        ├── 03-havuz.md            birleştirilmiş havuz (≤ 20 fikir)
        ├── 04-puanlama.md         rubrik puanları + sıralama
        ├── 05-secim.md            seçtiğin fikir ve notların
        ├── 06-degerlendirme/      7 rol raporu (her turda üzerine yazılır; arsiv/tur-<T>/ altında her turun kopyası)
        ├── 07-sentez-v<N>.md      her turun geliştirilmiş sürümü
        └── 08-sunum/
            ├── sunum-plani.md     slayt akışı, demo, konuşma metni, prova takvimi
            └── soru-cevap.md      soru bankası, öldürücü 5 soru, stres provası
```

---

## Fikir kartı ve değerlendirme şablonu

Tüm üreticiler ve kurator her fikri aynı kartla yazar:

```markdown
### F-<ÖNEK>-<NN>: Başlık
- **Problem:** Kimin, hangi acısı (kanıt/link)
- **Çözüm:** 2-3 cümle
- **Hedef kullanıcı:**
- **Fark / neden şimdi:**
- **Rubrik uyumu:**
- **Yarışma süresinde MVP:** Ne gösterilecek
- **Tek cümle:** "X için Y" ya da tek cümlelik bir "vay"
- **Demo anı:** Jüriye "tekrar göster" dedirtecek an
- **Kazanma yolu:** 5 yoldan hangileri + hedef ödül
- **Ekip avantajı:** Ekibin hangi beceri, erişim ya da ilişkisi bu fikri güçlü kılıyor
- **En büyük risk:**
```

Agent'lar bu karta kendi satırlarını **ekleyebilir**, karttaki satırları **çıkaramaz**.

Değerlendirme raporları şu başlıklardan oluşur: **Değerlendirilen sürüm** · Tarih · **Karar**
(Güçlü / Şartlı / Zayıf) · En güçlü 3 yön · En kritik 3 sorun · Somut iyileştirme önerileri ·
Cevaplanması gereken sorular · **Puan X/10**. Tam şablon [CLAUDE.md](CLAUDE.md)'dedir.

---

## Kazanan örüntüler referansı

[referans/kazanan-oruntuler.md](referans/kazanan-oruntuler.md), 18 büyük hackathon'da kazanan
606 projenin analizine dayanır. Dosyada şunlar var:
- 8 kazanan örüntü
- **Kazanmanın 5 yolu:** derin etki, derin "vay", derin teknik, ödül hedefleme, girişime hazır
- Hackathon bulgularını kurumsal ideathon'a uyarlama tablosu
- Ajanların kullandığı kontrol listesi

Kural: Bu dosyadan **örüntü alınır, proje kopyalanmaz**. Brief veya rubrikle çelişirse brief ve
rubrik geçerlidir.

Kaynak: Ved Thakar, ["The Hackathon Winners Playbook: Patterns From 600+ Winning Projects"](https://app.notion.com/p/The-Hackathon-Winners-Playbook-Patterns-From-600-Winning-Projects-e5c1c82b9ed6827ea556013027079c50).
Dosya bu çalışmadan yararlanılarak Türkçe hazırlanmış bir özet ve uyarlamadır; özgün çalışmanın
hakları sahibine aittir.

---

## Tasarım ilkeleri

1. **Dosya üzerinden iletişim.** Her agent kendi dosyasını yazar. Agent'lar birbirini çağırmaz,
   orkestrasyonu komutlar yapar. Her adım denetlenebilir, tekrarlanabilir ve elle
   düzeltilebilir.
2. **Bağımsızlık, sonra çaprazlama.** Üreticiler normal modda birbirini okumaz. Çaprazlama
   yalnızca hibrit modda ve kaynak ID'leriyle yapılır.
3. **Kanıt yoksa iddia da yok.** Web araştırması yapan agent'lar her iddiaya link koyar.
   Kaynak bulamazlarsa "bulunamadı" yazar. Soru-cevap koçu kaynaksız rakamları "doğrulanmalı"
   diye işaretler.
4. **Rol saflığı.** Şeytanın avukatı övgü yapmaz. Jüri simülatörü kibar değildir. Sunum mimarı
   fikri değiştirmez, sadece anlatır.
5. **İnsan döngüde.** Brief onayı, fikir seçimi ve tur kararları atlanamaz.
6. **Durum açıkça tutulur.** Her komut `durum.md`'yi okur ve yazar. Yarım kalan iş
   kaybolmaz.
7. **Gizlilik.** Ekip bilgileri dış servislere gönderilmez.
8. **Etik sınır.** Joker dahil hiçbir agent yasa dışı veya etik dışı fikir üretmez.
9. **Türkçe.** Tüm prompt'lar ve çıktılar Türkçedir.

---

## İpuçları ve sık sorulanlar

**Ekibi her yarışmada yeniden mi anlatacağım?** Evet, bilerek böyle. Brainova'yı farklı ekipler
kullanabilir, aynı ekip de yarışmadan yarışmaya değişir. Ama sıfırdan başlamak zorunda değilsin:
mülakat önceki bir yarışmanın `00-ekip.md`'sini kopyalayıp sadece "bu yarışmada ne değişti?"
diye sorabilir.

**Ekip tanımlamadan çalışır mı?** Evet. Agent'lar "genel bir takım varsayıldı" diye not
düşer. Ancak "Ekip avantajı" satırları boş kalır, CTO'nun planı ve sunumdaki konuşmacı
dağılımı genel olur.

**Bir değerlendirme turu yarıda kaldı.** `/durum <slug>` nerede kaldığını gösterir. Ardından
`/fikir-degerlendir <slug>` komutu eksik rolleri tamamlamayı önerir.

**Sadece bir rolün görüşünü yenilemek istiyorum.** `/fikir-degerlendir <slug> cto`. Moderatör
diğer raporların eski sürüme ait olduğunu bilir.

**Brief'te yanlış bir şey var.** Açık sorulara cevap ver ve brief'i güncellet ya da
`01-brief.md`'yi elle düzenle.

**Kaç tur değerlendirme yapmalıyım?** Genelde 2-3 tur yeterli olur. `durum.md`'deki "Tur
geçmişi" ortalama puanın nasıl değiştiğini gösterir. Puan artık yükselmiyorsa dur.

**Sunumdan önce fikir değişti.** Önce `/fikir-degerlendir`, ardından `/sunum-hazirla`'yı
yeniden çalıştır. Sunum dosyaları hangi sentez sürümüne dayandıklarını yazar.

**Çıktıyı Word'e çevirmek istiyorum.** `pandoc 03-havuz.md -f gfm -t docx -o 03-havuz.docx`

**Hangi model?** Agent'lar `model: inherit` kullanır. Moderatör ve sunum mimarı için güçlü bir
model önerilir.

---

## Bilinen sınırlar

- **Yarışmadan sonra öğrenmiyor.** Sonuç ve jüri geri bildirimi sisteme henüz geri dönmüyor
  (yol haritasında P3).
- **Jüri kalibrasyonu az veriyle çalışır.** Geçmiş edisyon başına genelde 3-10 proje bulunur ve
  bunlar kısa haber metinleridir. Sonuç bir uyarıdır, kesin ölçüm değildir. Simülatör hâlâ tek
  bakış açısından puanlıyor (çoklu persona P2'de).
- **Referans hackathon ağırlıklı.** Türk kurumsal ideathon'larına özgü örüntüler henüz yok.
- **graphify manuel güncellenir.** Bilgi grafiği her komuttan sonra otomatik güncellenmez,
  `/hafiza guncelle` gerekir. Güncelleme token maliyeti doğurur.

---

## Yol haritası

### ✅ P1: Tamamlandı (2026-12-04)

- [x] **`durum.md` + kaldığı yerden devam + kısmi tur** (`/durum`, `/fikir-degerlendir <slug> roller`)
- [x] **graphify hafıza katmanı** (`/hafiza`)
- [x] **Ekip bağlamı** (her yarışmada yeniden sorulur, `00-ekip.md`; 2026-12-04'te kalıcı profil kaldırıldı)
- [x] **Aşama 4: `/sunum-hazirla`** (sunum-mimari + soru-cevap-kocu)

### P2: Kaliteyi artıranlar (sıradaki)

- [x] **Jüri kalibrasyonu** (2026-12-04). Geçmiş edisyon projeleri kör puanlanır, gerçek
      dereceyle karşılaştırılır; brief onayında ağırlık önerisi ve sapma notu gelir.
- [ ] **Çoklu jüri personası.** Tek simülatör yerine 3 jüri profili (akademisyen, kurum
      yöneticisi, yatırımcı) puanlar. Puanlar arasındaki fark tartışmalı fikirleri gösterir.
- [ ] **Çeşitlilik bekçisi.** Kurator havuzun örüntü dağılımını raporlar ve tek şeride
      yığılmayı uyarır.
- [ ] **Brief onayında rubrik ağırlıklarının sorulması.**

### P3: Sistemi öğrenen hale getirenler

- [ ] **`09-sonuc.md` ve `/retro <slug>`.** Yarışma sonucu, jüri yorumları ve "ne işe yaradı"
      kaydedilir. Tur arşivi (`06-degerlendirme/arsiv/`) ve sentezlerdeki "Kaynak rol"
      sütunu ile hangi değerlendirici rolünün fikri gerçekten iyileştirdiği ölçülür. Dersler `referans/`'a ve graphify
      grafiğine işlenir.
- [ ] **`/referans-ekle <kaynak>`.** Yeni bir playbook ya da kazanan listesi kaynaklı olarak
      `referans/`'a özetlenir.
- [ ] **Türkiye referans seti.** Teknofest, kurumsal ideathon'lar ve belediye yarışmaları.
- [ ] **`/disa-aktar <slug>`.** Havuz, puanlama, son sentez ve sunum planı tek bir Word/PDF
      dosyasında birleştirilir.
- [ ] **Örnek yarışma (`yarismalar/_ornek/`).** Tüm aşamaları dolu kısa bir örnek. Yeni
      kullanıcılar ve agent değişikliklerinin testi için kullanılır.

---

## Lisans

[MIT](LICENSE). Brainova'yı kullanabilir, değiştirebilir ve dağıtabilirsin; lisans metnini korumak yeterli.
`referans/kazanan-oruntuler.md` dosyasının dayandığı özgün çalışma bu lisansın kapsamında değildir
(bkz. [Kazanan örüntüler referansı](#kazanan-örüntüler-referansı)).
