# Brainova nasıl çalışır

[English explanation](en/how-it-works.md)

Brainova, bir yarışmaya hazırlanırken araştırmanı, seçeneklerini ve kararlarını düzenleyen
bir çalışma sistemidir. Yarışmanın belgelerini verirsin; sistem bunları anlaşılır bir özete
ve değerlendirme ölçütlerine dönüştürür. İstersen fikir üretir, kendi fikrin varsa onu inceler,
olgunlaşmış bir fikrin varsa sunum planı ve soru cevap hazırlığı yapar. Hangi fikrin seçileceğini,
hangi önerinin kabul edileceğini ve ne zaman bir sonraki aşamaya geçileceğini sen belirlersin.

Projenin temel fikri, tek bir uzun sohbet içinde her şeyi hatırlamaya çalışmak yerine çalışmayı
küçük, izlenebilir dosyalara ayırmaktır. Bir fikrin nereden geldiği, neden değiştiği, hangi
varsayımının açık kaldığı ve hangi kararın sana ait olduğu böylece görünür kalır.

## Sistemi çalıştıran parçalar

Brainova'yı tercih ettiğin Claude Code veya Codex ortamında açarsın. Bu araç dosyaları okur,
gereken model çağrılarını yapar ve sonuçları yazar. Repo kendi başına sürekli çalışan bir
servis veya bütün model sağlayıcılarına bağlanan bir API sunucusu değildir.

Ana kullanım terminalde Claude Code veya Codex oturumudur. `python brainova.py doctor`
yerel dosyaları ve araç sürümlerini denetler; `list` çalışmaları, `status <slug>` okunabilir
durumu gösterir. Bu giriş model başlatmaz. Ortak durum yardımcısı `scripts/brainova.py`
JSON çıktısını korur; iki giriş aynı işlemleri kullanır. [Terminal rehberi](terminal.md)
kurulum ve komutları açıklar.

Windows PowerShell'de `.\scripts\run-python.ps1 brainova.py doctor` aynı yardımcıyı
kurulu Python 3.11+ ile açar. Başlatıcı Microsoft Store kısayolunu atlar ve gerekirse
`uv` ile mevcut Python'u bulur; model çağırmaz veya Python indirmez.

Akıl yürütme işini AI aracı ve seçtiğin model yapar. Repodaki Markdown belgeleri rolü,
çalışma sırasını, kullanıcı kararlarını ve beklenen çıktı biçimini tanımlar. Python yardımcısı
ise dosyaları ve tur durumunu kontrol eder. Yardımcıyı çalıştırmak tek başına fikir üretmez
veya bir değerlendirme modeli çağırmaz.

Sistemde 18 uzman rol bulunması, 18 ayrı eğitilmiş model veya her istekte 18 zorunlu çağrı
anlamına gelmez. Bir rol, genel amaçlı modele belirli bir sorumluluk ve bakış açısı veren
talimatlar bütünüdür. CTO teknik gerçekliğe, hedef kullanıcı kullanım isteğine, moderatör ise
görüşler arasındaki ilişkilere odaklanır. Alt agent desteği varsa bu işler ayrı bağlamlarda
çalışabilir. Destek yoksa roller sırayla yürütülür; görüşlerin bağımsızlığı daha sınırlı olur.

## Claude Code ve Codex aynı mantığı nasıl kullanır

Ortak kurallar `brainova/kurallar.md`, çıktı biçimleri `brainova/formatlar.md`, roller
`brainova/roller/`, iş akışları `brainova/akislar/` altında bulunur. Rol ve akış adlarının
kataloğu `brainova/katalog.json` dosyasıdır.

Claude Code, `CLAUDE.md` ve `.claude/commands/` üzerinden akışlara girer.
Örneğin `/fikir-degerlendir kampus-2030` komutu ilgili ortak akışı okutur. Codex tarafında
`AGENTS.md` ve `.agents/skills/brainova/SKILL.md` aynı işi yönlendirir; `$brainova
kampus-2030 fikrimi değerlendir` diyebilirsin. Özel rol girişleri Claude'da `.claude/agents/`,
Codex'te `.codex/agents/` altındadır.

Bu giriş dosyaları rolün bütün mantığını ayrı ayrı içermez. Ortak rol dosyasını gösterir.
Böylece analoji ustasını iyileştirmek için iki ayrı prompt sürümü tutmak gerekmez.
`scripts/build_adapters.py`, katalogdan bu girişleri üretir; `--check` seçeneğiyle
dosyaların ortak kaynakla uyumlu olup olmadığı yazmadan kontrol edilir.

```mermaid
flowchart TD
    U[Kullanıcının isteği ve kararları] --> A[Claude Code veya Codex girişi]
    A --> C[Ortak kurallar ve seçilmiş iş akışı]
    C --> R[Gereken uzman roller]
    R --> F[Yarışmanın dosyaları]
    F --> S[Durum ve içerik kontrolü]
    S --> U
```

Araçların web erişimi, alt agent desteği, izinleri ve eşzamanlılık sınırları farklı olabilir.
Brainova kullanılabilir yeteneklerle ilerler. Web yoksa verilen belgeler kullanılır;
yapılmamış araştırma yapılmış gibi gösterilmez. Model ve hesap seçimini Brainova değiştirmez.

## İlk oturumda neler olur

Başlangıçta yarışmanın kaynağını, hedefini, kalan zamanı ve hangi noktadan geldiğini paylaşırsın.
Kaynak bir PDF, okunabilir link, yapıştırılmış metin veya kendi hazırladığın brief olabilir.
Kendi brief'in resmi bir şartname olarak sunulmaz. Kaynak yoksa sistem onu ister;
boş klasörü veya yönlendirme dosyasını gerçek belge sayarak analiz uydurmaz.

Yarışmanın kısa klasör adına slug denir. `kampus-2030` gibi bir ad, bütün çalışma dosyalarının
`yarismalar/kampus-2030/` altında toplanmasını sağlar. Dosya yollarını güvenli ve araçlar
arasında tutarlı tutmak için slug küçük ASCII harf, rakam ve aradaki tirelerden oluşur.
Yarışmanın insanlara görünen adı ve yazı dili bu sınıra bağlı değildir.

İlk kayıtta bütün aşamalar için boş çıktı dosyaları oluşturulmaz. Başlangıç yönün, kişi veya
ekip kapasiten ve durum kaydın hazırlanır. Brief, seçim ve sentez gibi dosyalar gerçek içerik
üretildiğinde ortaya çıkar. Böylece bir dosyanın varlığı tamamlanmış iş sanılmaz.

Yarışma analisti kaynakları okuyup `01-brief.md` ve `01-rubrik.md` dosyalarını hazırlar.
Brief yarışmanın amacını, temasını, teslim biçimini, takvimini, açık koşullarını ve sorularını
anlatır. Rubrik ise fikirlerin hangi kriterlerle ve hangi ağırlıklarla karşılaştırılacağını
tanımlar. Şartnamede olmayan ağırlıklar tahmin olarak gösterilir. Bunları kontrol eder,
gerekirse değiştirir ve onaylarsın. Sonraki işler kabul ettiğin bağlama dayanır.

## Üç farklı başlangıç yolu

### Fikrin yoksa

`kesif` yolunda yarışma bağlamından yeni seçenekler üretilir. Başlangıç önerisi üç üreticiden
üçer fikir ve kapalı hibrit turdur. Bu kapsamı değiştirebilirsin. Tam üretim beş bakış açısını
kullanır: problem avcısı, teknoloji kaşifi, analoji ustası, iş modeli mimarı ve joker.

Problem avcısı kimin hangi sorunu yaşadığını araştırır. Teknoloji kaşifi uygun teknolojileri
ve neden gerekli olduklarını inceler. Analoji ustası uzak alanlardaki mekanizmaları bu probleme
taşır. İş modeli mimarı değeri, ödeme ilişkisini ve deneme yolunu sorgular. Joker varsayımları
ters çevirerek seçenek alanını genişletir. Normal üretimde birbirlerinin fikirlerini okumazlar.

İstersen ardından hibrit tur açılır. Bu turda tamamlanmış normal fikirler okunur ve kaynak
ID'leri korunarak birleştirilir. Kaynak ID, bir fikrin veya parçanın nereden geldiğini izlemeye
yarar; modelin ortaya attığı her şeyi yeni ve bağımsız bir fikir gibi saymayı önler.

### Fikrin varsa

`fikrim-var` yolunda önce bağlam kurulur, sonra fikrin ortak karta dönüştürülür ve `05-secim.md`
içine kaydedilir. Sırf sistemde fikir üretimi aşaması var diye yeniden onlarca fikir üretmek
zorunda değilsin. Havuz ve jüri puanlaması da bu yolun zorunlu ön koşulu değildir.

Kart, problemini ve çözümünü görünür hale getirir. Anlamı değiştiren bir düzenleme gerekiyorsa
bu sana gösterilir. Sonra yalnız istediğin değerlendirme rollerini seçebilirsin: örneğin
CTO ile hedef kullanıcı. Böylece kaynaklarını belirli bir belirsizliği gidermeye ayırırsın.

### Sunuma hazırlanıyorsan

`sunum` yolunda mevcut kart, yarışmanın bağlamı ve teslim biçimi kontrol edilir. Eksik olan
bilgiler tamamlanır; değerlendirme turları bilinçli olarak atlanabilir. Kaynak kart doğrudan
`05-secim.md` veya kabul ettiğin bir sentez dosyası olabilir.

Sunum hazırlığı, henüz yapılmamış bir pilotu yapılmış veya planlanan özelliği çalışıyor gibi
göstermez. Gerçek demo, temsili gösterim ve doğrulanmamış sayı birbirinden ayrılır.

## Fikir kartı ve karşılaştırma

Ortak fikir kartı; problem, çözüm, hedef kullanıcı, fark, rubrik uyumu, yapılabilir deneme,
tek cümlelik anlatım, demo anı, kullanıcı hedefiyle ilişki, ekip avantajı ve ana riski taşır.
Bu biçim, gösterişli başlıkları değil aynı sorulara verilmiş cevapları karşılaştırmayı sağlar.

Kuratör aktif fikir dosyalarını okur, benzerleri birleştirir ve varsayılan olarak en fazla
20 adaylık havuz çıkarır. Her adaya `H-01` gibi bir ID verir; kaynak fikirleri kaybetmez.
Kullanıcının kendi getirdiği kart `U-01` gibi bir ID taşıyabilir.

Jüri simülatörü onaylı rubriğin her kriterine 1–5 puan ve gerekçe verir. Ağırlıklı toplam
`Σ(puan / 5 × ağırlık)` ile 0–100 aralığında hesaplanır. Bu karşılaştırma, gerçek jürinin
sonucu veya kazanma olasılığı değildir. Benzer kalitedeki fikirlere benzer puan verilmesi normaldir.

İlk sıralar sana gösterilir, ama seçim bütün havuzdan veya havuz dışından yapılabilir.
Örneğin 86 puanlı bir fikir daha geniş etki varsayımı taşıyabilir; 84 puanlı başka bir fikir
senin sürene ve öğrenme hedefine daha uygun olabilir. Düşük puanlı olanı seçtiğinde kararın
gerekçesiyle kaydedilir; sistem onu sessizce üst sıradaki fikirle değiştirmez.

## Değerlendirme ve sentez

Yedi değerlendirme rolü farklı sorular sorar. Jüri üyesi yarışma ölçütlerine, hedef kullanıcı
kullanma isteğine, yatırımcı pazar ve gelir mantığına, CTO teknik ve operasyonel kapasiteye,
rakip araştırmacısı benzer çözümlere, şeytanın avukatı başarısızlık ihtimallerine, regülasyon
ve etik rolü veri, mevzuat ve erişilebilirlik risklerine odaklanır.

Her rol bütün proje hakkında son söz söylemez. Teknik fizibilitede yüksek puan alan bir fikir
kullanıcı isteği veya iş modeli bakımından hâlâ zayıf olabilir. Simüle bir hedef kullanıcının
yorumu da gerçek bir görüşme yerine geçmez. Bu ayrımlar puanları tek bir başarı sayısı gibi
yorumlamayı önler.

Bir tur başlamadan hangi kartın değerlendirileceği, kartın içerik özeti, seçilmiş roller ve
hedef sentez adı sabitlenir. Her rol kendi dosyasını yazar. Moderatör bu raporlardan ortak
görüşleri, çatışmaları ve somut iyileştirme önerilerini çıkarır. Sonuç `07-sentez-v1.md` gibi
yeni bir dosyadır; önceki kullanıcı kartının üzerine gizlice yazılmaz.

Sentezdeki değişiklik listesi hangi rolün hangi öneriye kaynak olduğunu ve önerinin kullanıcı
tarafından kabul edilip edilmediğini gösterir. “Bunu ekleyelim” ile “kullanıcı bunu seçti” aynı
şey değildir. Yeni tur, yön değişikliği veya sunuma geçiş kararı sana aittir.

## Çalışma nasıl hatırlanır

Çalışmanın hafızası sohbet geçmişinden daha geniştir. `00-yonelim.md` hedefini ve kararlarını,
`00-ekip.md` gerçek kapasiteni, `durum.json` işlem durumunu tutar. `durum.md`, işlem kaydının
okunabilir görünümüdür. Yeni bir oturum bu dosyaları okuyarak kaldığın yeri anlayabilir.

SHA256 içerik özeti, dosyanın o andaki içeriğine bağlı bir parmak izidir. Aynı dosya adını
koruyup metni değiştirsen bile özet değişir. Böylece eski bir karta yazılmış değerlendirme,
sırf dosya adı aynı diye güncel sayılmaz. Brief ve rubrik onayı da içeriklerine bağlıdır;
onlardan biri değiştiğinde eski onay güncel kabul edilmez.

İki rollü bir turda yalnız CTO bittiyse sonraki oturum hedef kullanıcıdan devam edebilir.
İki rapor da hazırsa yalnız moderatör beklenir. Sentez yazılıp arşiv kapanışı yapılmadan
oturum kesildiyse roller yeniden çalıştırılmaz; kalan iş arşivlemedir. Turun girdisi veya
rubriği ortada değişmişse sistem bunu gösterir ve hangi içerikle devam edileceğini netleştirir.

Tamamlanan turun raporları, girdi kartı ve sentezi `06-degerlendirme/arsiv/tur-1/` gibi bir
klasöre kopyalanır. Gelecek turda canlı rol dosyaları güncellense de geçmiş kopyalar korunur.
Aynı bilgisayardaki bu arşiv, ayrı cihaz veya özel depoda tutulacak yedeğin yerine geçmez.

## Sunum çıktıları

Sunum mimarı kartı slayt akışına, demo senaryosuna, konuşma metnine, materyal listesine ve
prova planına dönüştürür. Soru cevap koçu kalan risklerden olası jüri soruları, kanıtlı kısa
cevaplar ve gerektiğinde yedek slaytlar çıkarır. İkisi aynı kaynak karta dayanır.

Sonuçlar `08-sunum/sunum-plani.md` ve `08-sunum/soru-cevap.md` dosyalarıdır. Bunların varlığı
otomatik olarak bir PowerPoint veya PDF hazırlanmış olduğu anlamına gelmez. Kaynak kart
değişirse eski kartın anlatımını taşıyan sunum da eski sayılır. Yeni içerik üretilmesi
istenirse mevcut çıktılar korunarak güncellenir.

## Dosyalar ve paylaşım

| Konum | Görevi |
|---|---|
| `brainova/` | Paylaşılan kurallar, roller, akışlar ve biçimler |
| `.claude/`, `.codex/`, `.agents/` | Araçlara özel girişler |
| `scripts/` | Durum, giriş üretimi ve doğrulama yardımcıları |
| `yarismalar/_sablon/` | Yeni çalışma için başlangıç belgeleri |
| `yarismalar/<slug>/` | Senin yarışman, ekip bilgilerin ve üretilen dosyalar |
| `ornekler/` | Herkesin inceleyebildiği, açıkça kurgu olarak etiketlenmiş örnek |
| `referans/` | İlham ve kontrol için ek kaynaklar |
| `docs/` | Kullanım, katkı ve uyumluluk belgeleri |

Kişisel yarışmalar ve türetilmiş grafik varsayılan olarak Git'e girmez. Bu nedenle repoyu
güncellemek özel çalışmanı yedeklemek anlamına gelmez. Bu ayrım dosyaları otomatik olarak
GitHub'a göndermeyi önler; AI aracının okuduğu içeriğin seçilen serviste işlenmesini engellemez.
Ekip bilgilerini araştırma sorgularına eklememek ve gerekli olmayan kişisel bilgileri
paylaşmamak ayrı bir çalışma kuralıdır.

## Çalışmanın dili

Türkçe veya İngilizce çalışma seçebilirsin. Yeni İngilizce istekte kayıt `en`, Türkçe istekte
`tr` olur; açık dil tercihin önceliklidir. Aynı tercih `durum.json` ve yönelim dosyasına
kaydedilir. Başlangıç şablonları, durum mesajları ve bundan sonra üretilen metinler buna uyar.
`python scripts/brainova.py language kampus-2030 en` yalnız bu dil tercihini değiştirir.

Dosya adları ve ID'ler çeviri sırasında değişmez. Yeni raporlardaki `Input`, `Round`,
`Verdict` ve `Score` gibi makine alanları da sabittir; gövde seçtiğin dilde yazılır. Yardımcı
eski Türkçe raporları da okur. Böylece İngilizce başlık kullanmak veya sonraki mesajda dil
değiştirmek, aynı turdaki geçerli raporları otomatik olarak geçersiz kılmaz.

Dil seçimi geçmiş belgeleri çevirmek anlamına gelmez. Eski brief ve kartların içerikleri,
onayları ve arşivleri korunur. Var olan bir belgeyi gerçekten çevirmeyi istediğinde metin
değişeceği için normal onay ve içerik güncelliği kuralları uygulanır. [Dil rehberi](diller.md)
komut adlarını ve tam destek kapsamını açıklar.

## İsteğe bağlı katmanlar

Jüri kalibrasyonu, geçmiş edisyonlardan bulunan kaynaklı projelerin karşılaştırılmasıdır.
Gerçek sonuçlar ayrı tutulurken kör kartlar puanlanır; modelin geçmiş sıralamayla ne kadar
uyuştuğu incelenir. Veri az veya eksik olabilir. Aynı sette ağırlık ayarlamak bağımsız
başarı doğrulaması sağlamaz; önerilen tahmini ağırlıklar ancak sen kabul edersen uygulanır.

Graphify ise çalışmalar arasındaki kavram ve ilişkilere bakmak için isteğe bağlı bilgi
grafiğidir. Türetilmiş, güncellenmesi gereken bir haritadır. Hangi turun açık olduğunu veya
hangi kararı verdiğini belirlemek için kullanılmaz. İlk kullanımda bu katmanlar gerekmez.

[Pixel Agents](pixel-agents.md) ise Claude oturumunu ve ayrı alt agent etkinliğini
yerel tarayıcıda bir piksel ofisi olarak gösterir. Gözlemci Claude'un kayıtlı oturumunu
izler; Brainova'nın onaylarını, rollerini veya tur durumunu yönetmez. Bu bağlantı yalnız
Claude Code içindir; Codex etkinliği görselleştirilmez. Kurulumu repo dışındadır ve ayrıca
Node.js 20+ gerektirir. Gömülü terminal, hook ve bütün oturumları izleme kapalı tutulur.
Ofisteki bir karakterin beklemesi, Brainova raporunun tamamlandığı anlamına gelmez;
güncel işlem durumu dosyalardan ve `status` yardımcısından okunur.

## Sıradan bir kullanım örneği

Bir kampüs yarışmasına tek başına katıldığını ve iki haftada sekiz saat ayırabildiğini düşün.
Hedefin küçük bir fiziksel denemeyle öğrenmek olsun. Kaynak belgeni verip yazılım geliştirmek
istemediğini söylersin. Brief ve kriterleri kontrol edersin. Fikrin yoksa birkaç üreticiden
seçenek istersin; hazır kitap paylaşım masası fikrin varsa doğrudan onun kartını oluşturursun.

Yalnız CTO ve hedef kullanıcı değerlendirmesini seçersin. Bir rol izin ve kapanış
sorumluluğunu, diğeri sabit saatin kullanım isteğine etkisini sorgular. Moderatör bu görüşleri
aynı karta işlerken uygulama geliştirmeme kararını korur. Yapılmamış bir pilotu başarı gibi
anlatmaz. Saha izni veya katılım bilgisi gerekiyorsa yeni bir metin turunun bunu çözemeyeceğini
gösterir. Hangi öneriyi alacağını seçer, sonra sunum hazırlığına geçersin.

Bu örneğin tamamlanmış kurgu dosyaları [Kampüs Paylaşım örneğinde](../ornekler/kampus-paylasim/README.md)
bulunur. Gerçekten başlamak için [başlangıç rehberini](baslangic.md), teknik destek kapsamı için
[araç desteğini](arac-destegi.md), denemelerin kapsamı için [uyumluluk kaydını](uyumluluk-kontrolu.md) okuyabilirsin.
