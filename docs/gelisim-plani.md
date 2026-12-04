# Brainova gelişim planı

[English](en/development-plan.md) · [README](../README.md)

Son güncelleme: **2026-12-04**

Hedef: Repoyu ilk kez indiren birinin kendi yarışmasını güvenle başlatabildiği,
kullanıcı kararlarıyla ilerleyen ilk genel kullanım sürümünü hazırlamak.

Bu belge oturumlar arasında gelişim planını ve ilerlemeyi saklar. Planın kaydedilmesi,
aşağıdaki uygulama işlerinin tamamlandığı anlamına gelmez. Hangi işin yapılacağını
kullanıcının güncel isteği belirler.

## Kaldığımız yer

- **Durum:** 1. aşama sürüyor; temiz kopya, PowerShell başlatıcısı ve altı uzak CI kontrolü doğrulandı.
- **Mevcut aşama:** 1 — Mevcut sürümü sabitleme.
- **Sıradaki iş:** İlk sürüm adayının destek kapsamını ve bilinen sınırlarını içeren
  notları hazırlamak. Entegrasyon [PR #1](https://github.com/alitalhagezgin/brainova/pull/1) ile izlenir.
- **Başlangıç doğrulaması:** 66 otomatik test, 52 üretilmiş giriş ve belge bağlantısı
  kontrolleri geçti. Bu sonuç uzak CI çalıştırması veya bütün platformların canlı onayı değildir.
- **Mevcut temel:** Ortak çekirdek, Claude Code/Codex girişleri, Türkçe/İngilizce kullanım,
  terminal yardımcıları, Windows PowerShell başlatıcısı ve isteğe bağlı Pixel Agents gözlemcisi.
- **Canlı denemelerin kapsamı:** [Uyumluluk kaydında](uyumluluk-kontrolu.md).
- **Entegrasyon doğrulaması:** [Temiz kopya, PowerShell ve GitHub CI kaydı](test-sonuclari/2026-12-04-integration.json).

Yeni Codex oturumunda şu isteği yazabilirsin:

```text
docs/gelisim-plani.md dosyasını oku. Mevcut kodu ve Git durumunu kontrol et;
planda kaldığımız yerden devam edelim.
```

İş tamamlandıkça ilgili kutuyu işaretle, tamamlanma ölçütünü doğrula ve bu bölüme sonraki
somut işi yaz. Türkçe ve İngilizce planı birlikte güncelle; test sonuçlarının kanıtını
ve varsa kalan sınırları belirt. Önceki bir kontrolü yeni çalıştırılmış gibi raporlama.

## Uygulama sırası

| Sıra | Aşama | Tamamlanma ölçütü |
|---|---|---|
| 1 | Mevcut sürümü sabitleme | Temiz klonda kurulum çalışıyor; gerçek CI sonuçları kayıtlı. |
| 2 | Çalışma verilerinin güvenilirliği | Kesinti ve çakışan işlemler sessiz veri kaybına yol açmıyor; geri dönüş denenmiş. |
| 3 | Terminalde ilk kullanım | Yeni kullanıcı çalışma alanını hazırlayıp doğru AI oturumunda ilk isteğini verebiliyor. |
| 4 | Agent çıktılarının kalitesi | Biçim kontrollerinin yanında içerik kalitesi de kayıtlı örneklerle değerlendiriliyor. |
| 5 | Açık kaynak kullanımını doğrulama | İlk kullanıcı sorunları ele alınmış; dışarıdan küçük bir katkı tamamlanabiliyor. |
| 6 | İhtiyaca göre genişleme | Eklemeler somut kullanıcı ihtiyacına ve doğrulanmış desteğe dayanıyor. |

## 1. Mevcut sürümü sabitleme

- [x] Bekleyen değişiklikleri inceleyip anlaşılır değişiklik paketlerine ayır.
- [x] Yalnız paylaşılabilir dosyaları içeren temiz bir kopyada kurulum ve ilk çalışmayı doğrula.
- [x] Windows PowerShell başlatıcısını, gerçek Python ve Store kısayolu gibi farklı ortamlarla sına.
- [x] GitHub CI matrisini Windows/macOS/Linux ve Python 3.11/3.13 için çalıştır; gerçek sonuçları kaydet.
- [ ] Destek kapsamını ve bilinen sınırları içeren ilk sürüm adayının notlarını hazırla.

**Çıktı:** Yeniden kurulabilen, kontrolleri kayıtlı ilk sürüm adayı.
Temiz kopya denemesi kişinin mevcut yarışmalarına veya makineye özel ayarlara dayanmamalı.

**2026-12-04 ilerlemesi:** Ortak çekirdek/araç girişleri, terminal/dil yardımcıları,
isteğe bağlı Pixel Agents ve belgeler tek entegrasyon PR'ında incelenecek şekilde gruplandı.
Git indeksindeki 190 paylaşılabilir dosya denetlendi. İndeksten çıkarılan temiz kopyada
66 test, 52 giriş, belge kontrolleri, `doctor`, boş liste, İngilizce başlangıç ve iki
durum girişi geçti. PowerShell 5.1 ve 7'de Store kısayolu/uv, PATH'teki gerçek Python ve
Python bulunamaması senaryoları doğrulandı. GitHub'da altı matris hücresi başarıyla
tamamlandı. [Entegrasyon kaydı](test-sonuclari/2026-12-04-integration.json) denenen commit'i
ve gerçek CI bağlantısını içerir; yeni model çağrısı yapılmadı.

## 2. Çalışma verilerinin güvenilirliği

- [ ] Aynı yarışmanın durum kaydını değiştiren eşzamanlı işlemleri tespit et ve güvenli biçimde durdur.
- [ ] Mevcut atomik yazmayı geçici dosya çakışmaları ve süreç kesintileri bakımından güçlendir.
- [ ] Bozuk veya eksik durum alanlarını anlaşılır hatalarla bildir; kullanıcı verisini tahminle düzeltme.
- [ ] Kullanıcının seçtiği özel bir konuma yedekleme ve geri yükleme yolunu geliştir ve doğrula.
- [ ] Tur kapatma, iptal ve kesinti sonrası devam senaryolarını bu davranışlarla birlikte sına.

**Çıktı:** Çakışma veya kesintide korunabilen ve geri yüklenebilen çalışma verileri.
Durum kaydının korunması, farklı agent'ların kendi rapor dosyalarına paralel yazmasını
gereksiz yere engellememeli. Tur arşivi, cihaz kaybına karşı ayrı yedek yerine geçmez.

## 3. Terminalde ilk kullanım deneyimi

- [ ] Mevcut yardımcılar üzerinde kısa, etkileşimli bir başlangıç yönlendirmesi tasarla.
- [ ] Araç, dil ve çalışma klasörü seçimini açıklığa kavuştur; kullanıcının hedefini koru.
- [ ] `doctor` ve diğer hata mesajlarını seçilen dilde uygulanabilir sonraki adımlarla geliştir.
- [ ] İşletim sistemi komutlarıyla Claude/Codex konuşmasına yazılan istekleri örneklerde açıkça ayır.
- [ ] Yeni kullanıcının kurulumdan ilk çalışma alanına geçişini yardım almadan denetle.

**Çıktı:** İlk kullanıcının takıldığı noktaları gideren terminal başlangıcı.
Yardımcı, mevcut ortak durum işlemlerini kullanmalı; model yürütme seçilen AI oturumunda kalmalı.

## 4. Agent çıktılarının kalitesini ölçme

- [ ] İngilizce Claude denemelerini başlangıç, değerlendirme ve devam senaryolarıyla genişlet.
- [ ] Öncelikli üretici, CTO, hedef kullanıcı, moderatör ve sunum rollerini uygun ortamlarda ayrı bağlamlarla sına.
- [ ] Kullanıcı kararına bağlılık, kaynak/varsayım ayrımı ve kapasiteye uygunluk için içerik değerlendirmesi hazırla.
- [ ] Kesinti sonrası yalnız eksik işin sürmesini ve geçerli dosyaların korunmasını doğrula.
- [ ] Otomatik biçim kontrollerini, elle içerik incelemesini ve gerçek model denemelerini ayrı kaydet.

**Çıktı:** Hangi araç, dil ve rol davranışının gerçekten denendiğini gösteren kalite kaydı.
Canlı denemeler küçük senaryolarla, süre ve kullanım sınırlarıyla yürütülür. Simüle görüş,
plan veya doğrulanmamış sayı gerçek saha bulgusu olarak değerlendirilmez.

## 5. Açık kaynak kullanımını doğrulama

- [ ] 3–5 gönüllüyle temiz kurulum ve ilk kullanım denemeleri planla.
- [ ] Ortak takılma noktalarını kaydet, önceliklendir ve ilgili düzeltmeleri doğrula.
- [ ] PR şablonu ve dış katkıya uygun küçük görev listesi hazırla.
- [ ] Yükseltme, sürüm uyumluluğu ve mevcut çalışma dosyalarının korunmasını belgele.
- [ ] Dışarıdan bir katkıcının küçük bir değişikliği yerel kontrollerle tamamlayabildiğini doğrula.

**Çıktı:** Kullanımı ve katkı yolu gerçek kişilerle denenmiş ilk genel kullanım sürümü.
Geri bildirim örneklerinde kişisel yarışma, oturum veya hesap bilgileri paylaşılmaz.

## 6. İhtiyaca göre genişleme

- [ ] Kullanıcı geri bildirimlerinden somut ihtiyaçları seçip küçük geliştirme paketleri oluştur.
- [ ] Talep edilen yeni araç adaptörlerini [ortak destek sözleşmesine](arac-destegi.md) göre değerlendir.
- [ ] Çıktı paylaşımı ve dışa aktarma seçeneklerini gerçek kullanım ihtiyacıyla geliştir.
- [ ] Pixel Agents sürüm uyumluluğunu ayrı denemelerle sürdür.
- [ ] Codex görselleştirmesini ancak uygun destek bulunup gerçek oturumla doğrulanırsa değerlendir.

**Çıktı:** Ortak çekirdeği koruyarak doğrulanmış ihtiyaçlara cevap veren ek bağlantılar.
Terminal ana kullanım; Pixel Agents isteğe bağlı gözlem katmanı olarak kalır. Yeni
bağlantılar kullanıcı kararlarının, brief onayının veya tur kaydının yerine geçmez.

## Önerilen kilometre taşları

| Hedef sürüm | Koşul |
|---|---|
| `v0.1.0-alpha.1` | 1. aşamanın ölçütlerini karşılayan ilk sürüm adayı |
| `v0.1.0` | 1–5. aşamaların ölçütleri ve kullanıcı denemeleriyle hazırlanan ilk genel kullanım sürümü |
| Sonraki sürümler | 6. aşamadaki doğrulanmış ihtiyaçlara göre belirlenir |

Bu adlar plan önerisidir; yayımlanmış sürüm veya tarih taahhüdü değildir.
Yerel doğrulama komutları ve katkı yöntemi [katkı rehberinde](../CONTRIBUTING.md) bulunur.
