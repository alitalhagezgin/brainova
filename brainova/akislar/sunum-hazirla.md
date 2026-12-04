# Sunum hazırlığı

1. Kullanıcının istediği kartı seç. Açık tur varsa bitmemiş değerlendirme olduğunu belirt;
   kullanıcı tamamlayabilir veya mevcut kartıyla devam edebilir. Önceki isteğinde bunu
   belirtmişse tekrar onay isteme. `sunum` yolunda `05-secim.md` doğrudan kaynak olabilir.
2. Dolu kart, güncel onaylı brief/rubrik ve teslim formatı gerekir. Eksikse yalnız gereken
   bağlamı tamamla. Sunum süresi bilinmiyorsa sor; kullanıcı belirtmeden devam istiyorsa
   5+3 dakika varsayımını açıkça yaz. Ekip yoksa kişi/rol bazında görev ver; üye uydurma.
3. Mevcut çıktıları yeniden yazma yetkisi yoksa sor; yetki varsa tarihli kopyalarını al.
   Kullanıcıya yeni değerlendirme turu dayatma; kalan risklerin nasıl anlatılacağını açıkla.
4. `sunum-mimari` ve `soru-cevap-kocu` aynı tam kart ve SHA256 ile çalışır. Sentez yoksa
   karttaki eksikleri değerlendirme raporu varmış gibi doldurma. Her iki çıktı da
   `Source card`, `Input SHA256`, `Date` satırlarını taşır; gövde kayıtlı çıktı dilindedir.
5. Sunum ve soru bankasını karşılaştır: istenen yedek slaytlar materyal listesinde bulunmalı,
   soru-cevaba bırakılan riskler soru bankasında ele alınmalı. Eksikleri tamamla; fikre yeni
   iddia veya özellik eklemek gerekirse öneri olarak kullanıcıya sun.
6. Süreyi kelime sayısı ve demo süresiyle kontrol et. Gerçek/mock, simüle persona ve doğrulanmamış
   sayılar görünür olsun. Gerçek bir deck/PDF üretilmediyse yalnız sunum planı üretildiğini söyle.
7. `decide` ile hangi karta dayanıldığını kaydet, `refresh` yap. Slayt/süre, ana mesaj, demo anı,
   önemli hazırlık görevleri ve dosyaları göster. Yeni kart oluşursa bu çıktılar eski sayılır.
