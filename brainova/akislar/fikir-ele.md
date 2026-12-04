# Karşılaştırma ve kullanıcı seçimi

1. Güncel brief onayını ve aktif fikir dosyalarını doğrula. Dolu üretim yoksa kullanıcı kendi
   fikrini getiriyorsa kartını kaydet; aksi halde üretim öner. Yalnız klasör varlığı yeterli değildir.
2. Yeniden eleme istenmiş ve dolu havuz/puanlama varsa mevcut yetkiyi kontrol et; önce kopyalarını
   tarihli arşive al. Yalnız aktif normal/hibrit dosya listesini `kurator` rolüne ver.
   Kuratör benzerleri birleştirir, kaynakları korur, varsayılan olarak en çok 20 fikir sunar.
3. `juri-simulatoru` onaylı rubrikle 0–100 toplam hesaplar. Her kriterin gerekçesi vardır.
   Kalibrasyon kapalıysa bir satırla belirt; bunu akışı engelleyen hata sayma.
4. İlk 5'i göster ve bütün havuza erişim ver. Kullanıcı herhangi birini seçebilir, fikirleri
   birleştirebilir veya kendi kartını getirebilir. En yüksek puan otomatik seçim değildir.
   Kullanıcı seçimi zaten söylemişse tekrar sorma; açıklanmamışsa seçim bekle.
5. Seçilen tam kartı, kaynak ID'lerini, kullanıcı değişikliklerini ve tarihi `05-secim.md`
   içine yaz. Mevcut farklı bir seçimin üzerine yazılacaksa onu önce arşivle; sonraki sentezlerin
   eski seçime dayandığını bildir. Kullanıcının yeni seçim talebi olmadan eski seçimi değiştirme.
6. `decide <slug> "Seçim: H-02/U-01; gerekçe: ..."` ile kararı kaydet.

Değerlendirmeye geçmek için hangi rollerin istendiğini kullanıcının yönüne göre belirle.
