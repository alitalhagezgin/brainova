# Yerel dosyalar, yedekleme ve paylaşım

Git'e girenler ortak roller, akışlar, şablonlar, yardımcılar, belgeler ve açıkça kurgu olarak
etiketlenmiş `ornekler/` içeriğidir. `yarismalar/<slug>/`, `graphify-out/` ve yerel araç ayarları
varsayılan olarak Git dışında kalır. `_sablon/` istisnası boş başlangıç belgeleridir.

Bu ayrım dosyaların GitHub'a otomatik gönderilmesini önler; bilgisayardaki verilere erişim
kontrolü veya tümüyle çevrimdışı çalışma garantisi değildir. Seçtiğin AI aracının okuduğu içerik,
o aracın modeline/servisine gönderilebilir. Araç ve hesabının veri ayarları geçerlidir.
Ekip isimleri/ilişkileri web araştırma sorgularına dahil edilmemelidir. Gerekmedikçe rumuz kullan.

Çalışma yedeği için yarışma klasörünü ayrı, özel bir konuma kopyala. Her tur arşivi aynı
bilgisayarda geçmişi korur; cihaz kaybına karşı ayrı yedek yerine geçmez. Gitignore'daki
kuralları kaldırmak tüm özel yarışmaları paylaşılabilir hale getirebilir.

İsteğe bağlı Pixel Agents, tercihlerini ve gözlem durumunu `~/.pixel-agents/` altında
tutar; Claude'un kaydedilmiş oturumları kişisel çalışma içeriği taşıyabilir. Bu dosyalar
ve terminaldeki `?token=` erişim adresi paylaşılabilir repo içeriği değildir. Gözlemciyi
kapatmak Claude oturumunu veya yerel kayıtlarını silmez. Ayrıntılar [Pixel Agents rehberindedir](pixel-agents.md).

Açık örnek katkısı yapmak istersen ayrı bir `ornekler/` klasörü hazırla; kişisel/kurumsal
veriyi çıkar, kaynakların paylaşım hakkını kontrol et. Kendi yarışma dosyalarını hata raporuna
otomatik ekleme. Hata için kısa kurgu bir yeniden üretim örneği tercih et.
