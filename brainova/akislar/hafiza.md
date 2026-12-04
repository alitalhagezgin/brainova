# İsteğe bağlı bilgi grafiği

Temel yarışma akışı graphify olmadan çalışır. Bu akışı yalnız kullanıcı grafiği
oluşturmayı/güncellemeyi veya geçmiş çalışmalar arasında aramayı istediğinde kullan.

1. Önce bağlı graphify aracı/skill/CLI gerçekten var mı kontrol et. Yoksa kurulu gibi davranma;
   `docs/ileri-kullanim.md` içindeki kurulumu göster. Kurulumu kendiliğinden yapma.
2. Kurulu aracın kendi yönergesini uygula. Veri kapsamını açıkla: yarışma ve ekip içeriği
   işlenebilir, token maliyeti doğabilir. Sadece açıkça seçilmiş yarışma/ref kapsamını işle;
   diğer özel yarışmaları kendiliğinden kapsama katma.
3. Mevcut `graphify-out/` türetilmiştir. Bu sürümde eski `.claude/graf/birlestir.py` yardımcı
   betiği otomatik çalıştırılmaz; yeni ortak kaynak yolları ve ilişki kaybı davranışı için
   uyarlama gerektirir. Graf kurulumu temel desteğin tamamlanma koşulu değildir.
4. Sorguda iddiaların kaynak dosyalarını göster; INFERRED/AMBIGUOUS ilişkileri çıkarım olarak
   işaretle. Güncel tur veya onay sorusunu `durum` akışına yönlendir.

Mevcut grafiği kendiliğinden silme, yeniden üretme veya özel içeriği yayınlama.
