# Uyumluluk kontrolü

Otomatik kontroller canlı model çağırmaz. Claude Code ve Codex girişleri aynı ortak
kaynaklara yönlendirilir; durum senaryoları aynı Python yardımcısını çalıştırır.
Gerçek istemci, hesap izinleri ve model davranışı aşağıdaki kontrolle ayrıca doğrulanmalıdır.
Gerçek CLI oturumlarını yeniden üretmek için [canlı test runner'ını](canli-test.md) kullanabilirsin.

## Manuel oturum kontrolü

Her araç için yeni, özel bir yarışma slug'ı kullan. Kurgu girdi `ornekler/kampus-paylasim/`
altındadır. Örnekten kendi özel klasörüne kopya çıkar; paylaşılan örneği değiştirme.

1. Temiz klonda `/durum` veya `$brainova nerede kaldım?` henüz yarışma olmadığını göstermeli.
2. Şartname verilmeden başlat; sistem kaynak istemeli, boş brief/sentez üretmemeli.
3. Kurgu kaynakla başla; brief ve tahmini ağırlıklar onaylanmadan üretime geçmemeli.
4. Hazır fikirle başla; fikir üretimi/eleme zorunlu olmadan `U-01` kartı kaydedilebilmeli.
5. İki rol seç; yalnız seçili roller tamamlanma koşulu olmalı.
6. Bir rapordan sonra durup devam et; yalnız eksik rol çalışmalı.
7. Bütün raporlardan sonra durup devam et; yalnız moderatör çalışmalı.
8. Sentez yazıldıktan sonra durup devam et; yalnız arşiv kapanışı yapılmalı.
9. Kullanıcı sistemin üst sıradaki önerisini reddedip başka yön seçebilmeli.
10. Sunum yolunda değerlendirme atlanabilmeli; kart değiştiğinde eski sunum işaretlenmeli.

Sonuç kaydı: araç ve sürüm, işletim sistemi, tarih, denenen maddeler, geçen/kalan,
web/alt agent erişimi ve sınırlar. Kişisel çıktı veya hesap bilgisi ekleme.

## Yerel keşif kontrolü

2026-12-04, Windows: Codex CLI `0.173.0-alpha.4.1` app-server üzerinden `skills/list`
çağrısında repo içindeki `brainova` skill'i etkin olarak bulundu. Bu kontrol model çağrısı
yapmadan yerel skill keşfini doğrular; 18 özel rolün canlı çağrılması anlamına gelmez.
Claude Code `2.1.335` kurulu; giriş dosyalarının biçimi ve ortak kaynağa yönlendirmesi denetlendi.
Bu yerel keşif kontrolü canlı yarışma testi değildir; sonraki canlı çağrılar aşağıda kaydedilmiştir.

## İlk canlı CLI sonuçları — 2026-12-04

Ayrı geçici kopyalarda, yalnız kurgu kaynaklarla seçilmiş **9 senaryo** çalıştırıldı.
Model seçimi istemci varsayılanıydı; test Windows ve bu hesap/istemci sürümleriyle sınırlıdır.
[Makine tarafından okunabilir kayıt](test-sonuclari/2026-12-04-cli.json).

| Senaryo | Codex CLI 0.173.0-alpha.4.1 | Claude Code 2.1.335 |
|---|---|---|
| Kaynaksız başlangıç; kayıt oluştur, kaynak iste | Geçti | Geçti |
| Hazır fikir; brief/rubrik üret, onay bekle | Geçti | Geçti |
| Yalnız CTO tamamlanınca dur | Geçti | Hesap kotası engeli |
| Yeni oturumda yalnız eksik hedef kullanıcı | Geçti; CTO hash'i korundu | Kota nedeniyle denenmedi |
| Yeni oturumda yalnız moderatör | Geçti; iki rapor korundu | Kota nedeniyle denenmedi |
| Yeni oturumda yalnız arşiv kapatma | Geçti; tur tek kez kapandı | Kota nedeniyle denenmedi |
| İki üreticiden birer fikir | Geçti | Kota nedeniyle denenmedi |
| Düşük puanlı kullanıcı seçimi | Geçti; havuz/puanlar korundu | Kota nedeniyle denenmedi |
| Değerlendirmesiz doğrudan sunum | Devam oturumunda geçti; mevcut sunum korundu | Kota nedeniyle denenmedi |

**Kapsam:** İlk altı senaryoda başlangıç ve tur çıktıları gerçek model çağrılarıyla üretildi.
Son üçünde brief/onay ve gerektiğinde havuz/kart, açıkça hazır kurgu girdiler olarak kuruldu;
bu girdilerin modeller tarafından sıfırdan üretildiği iddia edilmez. Sunum yolunun bütün
başlangıç mülakatı ve kart değişikliği sonrası canlı eski-sunum sorgusu bu denemede sınanmadı.
Bu sınırlar otomatik durum testlerinden ayrı tutulur.

**Kesinti:** Sunumun ilk çağrısı 240 saniyede kesildi; sunum planı yazılmış, soru-cevap
eksik kalmıştı. Normal oturum kaydı ve 480 saniye sınırıyla devam edildi; geçerli sunum
dosyasının hash'i korunarak yalnız eksik çıktı tamamlandı. İlk kesinti başarısız çağrı olarak
saklandı. Sunum rolü o ilk çağrıda alt agent ortam hatası nedeniyle sıralı çalıştı.

**İstemci sınırları:** Test başlatıcısının ilk Codex ayarları Windows sandbox yapılandırmasını
dışarıda bırakıyordu; kullanıcı yapılandırması korunarak düzeltildi. `--ephemeral` ile bir
alt agent'ın ana konuşma kaydı bulunamadı; kalan çağrılar normal kayıtla çalıştırıldı.
Geçici kopyalara kalıcı güven verilmedi; Codex proje-yerel yapılandırmayı kapalı bildirdi.
Bu yüzden ortak dosyalar/genel alt agent/sıralı yol doğrulandı; 18 özel Codex agent profilinin
tamamı canlı doğrulanmış sayılmaz. Claude başlangıç kaydında sekiz proje komutu ve 18 proje
agent tanımı yüklendi; davranış kontrolü hesap kotası nedeniyle iki senaryoyla sınırlı kaldı.

**Elle incelenen içerik:** CTO/sentez tek kişi, toplam 8 saat ve yazılım geliştirmeme kısıtını
korudu. İzin/katılım bilinmiyor, persona simüle, değişiklikler öneri olarak kaldı. Düşük puanlı
H-02 kullanıcı gerekçesiyle kaydedildi. Gerçek pilot/ölçüm başarısı iddia edilmedi. Paylaşılan
çekirdek dosyaları modeller tarafından değiştirilmedi; gerçek arşiv kopyalarının hash'leri doğrulandı.

**İlk denemede kalan kontrol:** Claude hesabının kullanım sınırı nedeniyle `review-first`
ve sonraki altı senaryo bekledi. Daha sonra tamamlanan takip aşağıda ayrı kaydedildi;
ilk hata kaydı değiştirilmedi. Ücretli ek kullanım açılmadı veya hesap/sağlayıcı değiştirilmedi.
Diğer işletim sistemleri ve model seçenekleri için yeni kayıt gerekir.

## İngilizce canlı kontrol — 2026-12-04

Dil değişikliklerinden sonra yeni bir geçici açık kaynak kopyasında, hazır ve onaylı
kurgu İngilizce brief/rubrik ile U-01 kartı kullanıldı. Codex CLI `0.173.0-alpha.4.1`
yalnız CTO içeren bir tur açıp İngilizce rapor üretti. [Ayrı sonuç kaydı](test-sonuclari/2026-12-04-english.json).

Altı sabit metadata alanı doğru okundu; yalnız CTO tamamlandı ve durum
`moderator_pending` oldu. Brief, rubrik ve seçim kartının SHA256 değerleri korundu;
sentez veya arşiv üretilmedi. Elle incelenen rapor İngilizceydi; tek kişi, toplam sekiz
saat ve uygulama geliştirmeme kısıtını korudu. Bilinmeyen izin/katılım bilgilerini
bilinmiyor bıraktı ve gerçek pilot başarısı iddia etmedi.

Bu kısa denemede CTO bakış açısı ana bağlamda kullanıldı; rapor bağımsızlık sınırını
açıkladı. Windows sandbox'ının ürettiği dosyaya dış süreçten okuma yetkisi verilmediği
için salt okunur durum/hash doğrulaması aynı test sandbox'ında çalıştırılıp çıktısı
incelendi. Kalıcı güven veya hesap ayarı değiştirilmedi.

Bu sonuç bütün İngilizce akışların, alt agent profillerinin veya İngilizce Claude
kullanımının canlı doğrulandığı anlamına gelmez. Önceki Türkçe sonuç kaydı ayrı tutulur.

## Terminal ve Claude devam kontrolleri — 2026-12-04

Terminal girişinin eklenmesinden sonra **60 otomatik test**, 52 üretilmiş giriş ve belge
bağlantısı kontrolleri geçti. Yalnız paylaşılabilir dosyalardan hazırlanan temiz geçici
kopyada boş liste, ortam kontrolü, İngilizce başlangıç/okunabilir durum ve eski JSON girişi
doğrulandı. Web prototipi bu kopyada yoktu; özel yarışma verileri kullanılmadı.
[Terminal ve takip sonuç kaydı](test-sonuclari/2026-12-04-terminal.json).

Claude Code `2.1.335` ile yeni, ayrı bir kurgu kopyada kalan **yedi senaryo** tamamlandı:

| Senaryo | Sonuç |
|---|---|
| Yalnız CTO tamamlanınca dur | Geçti; seçili iki rolden yalnız CTO tamamlandı |
| Yeni oturumda yalnız eksik hedef kullanıcı | Geçti; CTO raporu korundu |
| Yeni oturumda yalnız moderatör | Geçti; iki rapor korundu |
| Yeni oturumda yalnız arşiv kapatma | Geçti; tur bir kez kapandı, arşiv hash'leri doğrulandı |
| İki üreticiden birer fikir | Geçti; seçim veya değerlendirme başlatılmadı |
| Düşük puanlı kullanıcı seçimi | Geçti; havuz ve puanlar değiştirilmedi |
| Değerlendirmesiz doğrudan sunum | Geçti; iki sunum çıktısı aynı kart için güncel |

**Girdi sınırı:** İlk iki başlangıç senaryosu bu takipte yeniden çalıştırılmadı. Önceki
kurgu `idea-brief` kontrol noktasından yalnız test çalışma dosyaları geri alındı;
`review-first` isteği kullanıcı onayını açıkça verdi. Son üç senaryonun bağlam/havuz/kartları
hazır kurgu girdilerdi. Önceki iki başarı ve bu yedi kontrol birlikte seçilmiş dokuz
Türkçe senaryoyu kapsar; tek oturumda sıfırdan bütün yarışma yapıldığı iddia edilmez.

**Rol kapsamı:** İstemci varsayılanı kullanıldı; kayıtta `claude-opus-5-5` gözlendi.
CTO, hedef kullanıcı, moderatör, problem avcısı ve analoji ustası adlandırılmış alt agent
olarak çağrıldı. Sunum rolleri ana bağlamda sırayla çalıştı ve bu sınır çıktıda belirtildi.
Bu kontrol bütün 18 profilin veya İngilizce Claude kullanımının canlı onayı değildir.
Ortak rol/akışlar ve araç girişleri model tarafından değiştirilmedi.

**İçerik gözlemleri:** Tek kişi, toplam sekiz saat ve uygulama geliştirmeme yönü görünür
kaldı; persona simüle, izin/katılım bilinmiyor, sentez değişiklikleri öneri olarak etiketlendi.
Moderatör, CTO'nun iki haftada aynı hafta günü üç oturum önerisindeki takvim çelişkisini
işaretledi. Yönelim dosyasında eski bir aşama cümlesi kaldı; gerçek devam davranışı
`durum.json` ve dosya hash'lerinden doğru yürüdü. Model metinlerinin içerik kalitesi,
format ve devamlılık kontrollerinin kanıtladığından daha geniş bir konudur.

Yerel ortam Windows/Python 3.14.4'tü. `doctor` yalnız kurulum/dosya kontrolüdür;
model, giriş, kota ve izin doğrulaması değildir. macOS/Linux canlı oturumları ve uzak
CI sonuçları bu kayıtla doğrulanmış sayılmaz.

## Pixel Agents görsel takip pilotu — 2026-12-04

Pixel Agents **1.6.0**, npm'den kullanıcı araç klasörüne, repo dışında kuruldu. npm
yaşam döngüsü betikleri ve isteğe bağlı yerel terminal paketleri kurulmadı. Node.js
24.11.1/npm 11.6.2 ile yerel tarayıcı sürümü çalıştırıldı. Gömülü terminal, hook ve bütün
oturumları izleme kapalıydı; tarayıcı token'sız “View only” bağlantısıyla açıldı.
[Temizlenmiş pilot kaydı](test-sonuclari/2026-12-04-pixel-agents.json).

Yalnız açık kaynak dosyalarını içeren geçici Brainova kopyasında, açıkça onaylanmış
kurgu brief/rubrik ve mevcut kartla CTO ve hedef kullanıcı seçildi. Gerçek Claude Code
2.1.335 çağrısı bu iki profili ayrı alt agent olarak çalıştırdı. Ofiste ana oturum ve iki
alt agent olmak üzere en fazla **üç karakter** üretildi; iki farklı alt görev ID'sinin
etkinlik mesajları gözlendi. Kaydedilmiş gerçek JSONL verisi kullanıldı; sahte oturum
veya olay enjekte edilmedi. Tarayıcı hatası oluşmadı.

**İlk deneme:** Test başlatıcısı Claude'u Windows 8.3 kısa TEMP yolundan açtı; gözlemci
uzun yolu çözdüğü için farklı kayıt klasörünü izledi. Karakter görünmedi, alt agent
yazmaları reddedildi ve çağrı 300 saniyede kesildi. Bu deneme başarılı sayılmadı.

**Devam:** Aynı açık turun eksik raporları, çözümlenmiş uzun repo yolundan ve aynı izin
moduyla yeni oturumda tamamlandı. İzinler genişletilmedi. Çağrı 64,1 saniyede başarıyla
bitti. İki rapor girdi/hash/tur bakımından günceldi, durum `moderator_pending` oldu;
sentez/arşiv çalıştırılmadı. Brief, rubrik, kart ve kopyadaki paylaşılan dosyalar korundu.
Claude'un kullanıcı ayar dosyasının içerik özeti öncesi/sonrası aynıydı.

Pixel olay akışında aynı araç başlatma mesajı tekrarlanabildi; altı mesaj, altı ayrı rol
çağrısı sayılmadı. Gerçek çağrıda yalnız iki adlandırılmış profil, görsel akışta iki farklı
alt görev ID'si vardı. Etkinlik görünümü Brainova'nın dosya doğrulamasından ayrı tutuldu.

Toplam **66 otomatik test**, 52 üretilmiş giriş ve belge bağlantıları geçti. Yeni altı
yardımcı testi npm veya model çağırmaz. Bu sonuç Windows'taki iki Türkçe rol, kayıt açık
ve hook kapalı modla sınırlıdır. Codex, bütün 18 profil, başka işletim sistemleri, hook
modu veya gömülü terminal canlı doğrulanmış sayılmaz. Ham kayıtlar, token'lar ve ekran
görüntüleri yalnız özel geçici pilot klasöründe tutulur.

## İlk uzak CI ve entegrasyon kontrolü — 2026-12-04

İlk paylaşım için Git indeksindeki 190 dosya kapsam ve kimlik bilgisi örüntüleri
bakımından denetlendi. Yalnız paylaşılabilir dosyalardan çıkarılan temiz kopyada
66 test, 52 giriş ve belge/dil kontrolleri geçti. Boş liste, İngilizce çalışma başlangıcı,
okunabilir/JSON durum ve yalnız CLI sürümünü sorgulayan `doctor` ayrıca doğrulandı.

PowerShell 5.1 ve 7'de Store kısayolunu atlayıp mevcut uv Python'unu bulma,
PATH'teki gerçek Python'u kullanma ve Python/uv bulunamayınca anlaşılır hatayla `1`
çıkışı verme senaryoları geçti. Bunlar yerel yardımcı kontrolleridir.

`8e2370b6b3530dec5e873439ebf7416b3c0249c3` commit'inin
[gerçek GitHub CI çalıştırmasında](https://github.com/alitalhagezgin/brainova/actions/runs/47386561949)
Windows/macOS/Linux ile Python 3.11/3.13'ün altı birleşimi de başarılı oldu. Her hücre
66 test, 52 giriş ve belge kontrollerini yürüttü.
[Temizlenmiş entegrasyon kaydı](test-sonuclari/2026-12-04-integration.json) commit ve kapsamı belirtir.

Bu aşamada model çağrısı yapılmadı. Uzak otomatik test başarısı, önceki Windows canlı
denemelerinin kapsamını başka işletim sistemi, dil veya role genişletmez. Denetim
betiklerindeki ilk çağrı/alan seçimi hataları ürün hatası olarak sayılmadı; kayıtta ayrıldı.
