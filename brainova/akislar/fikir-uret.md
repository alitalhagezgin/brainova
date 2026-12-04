# Fikir üretimi

1. `status <slug>` çıktısını ve `00-yonelim.md` dosyasını oku. Güncel brief/rubrik için
   kullanıcı onayı yoksa başlangıç akışına dön. Kendi fikriyle gelen kullanıcıya yeni üretim
   dayatma; yalnız kullanıcı istediğinde çalıştır.
2. Kaydedilmiş üretici/sayı/hibrit kapsamını kullan. Yoksa öneri: `problem-avcisi`,
   `analoji-ustasi`, `is-modeli-mimari`, her biri 3 fikir, hibrit kapalı. Tam üretim
   5 rol × 6–8 fikir + isteğe bağlı rol başına 2–3 hibrittir. Maliyet doğuracak kapsamı
   kullanıcının isteği/kararıyla belirle; ayrıntı verilmişse yeniden sorma.
3. `02-fikirler/` altında dolu çıktı varsa mevcut yeniden üretme yetkisini kontrol et;
   yetki yoksa sor. Mevcut dosyaları `02-fikirler/arsiv/<tarih-saat>/` içine kopyaladıktan
   sonra yalnız seçilmiş rol dosyalarını güncelle. Yeni kapsamda yer almayan eski dosyaları
   havuza sessizce katma; aktif çıktı dosyalarını `00-yonelim.md` içinde listele.
4. Her seçilmiş üreticiyi normal modda ayrı bağlamda çalıştır. Çağrı: mutlak yarışma kökü,
   brief/rubrik, yönelim, varsa ekip (joker hariç), fikir sayısı ve kendi çıktı yolu.
   Diğer üreticilerin normal çıktıları bu aşamada okunmaz.
5. Hibrit istenmişse bütün normal çıktılar tamamlandıktan sonra seçilmiş hibrit rollerini
   çalıştır. Yalnız bu çalışmanın normal mod dosyalarını oku; paralel yazılan hibrit dosyalarını
   okuma. Kaynak fikir ID'leri korunur. Alt agent yoksa sıralı ve bağımsızlık sınırı belirtilerek ilerle.
6. Yalnız beklenen aktif dosyaları kontrol et. Ortak kart alanları, benzersiz ID'ler ve gerçek
   fikir sayısını doğrula. Kısmi kapsamı eksik tam üretim gibi gösterme. Hata veren rol varsa
   tamamlandı deme; kalan dosyayı belirt. Kaydedilmiş kapsamı `decide` ile günlüğe geçir.

Kapanış: toplam fikir, kısa başlık listesi, dosya yolları ve `fikir-ele` önerisi.
Özgünlük uyarılarını belirt; kullanıcının seçtiği yönü klişe gerekçesiyle yasaklama.
