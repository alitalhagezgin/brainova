---
description: Yarışmaların durumunu gösterir; slug verilirse durum.md'yi dosyalarla karşılaştırıp tutarsızlıkları düzeltir ve sıradaki adımı söyler.
argument-hint: [slug]
---

Argüman: `$ARGUMENTS` — boş olabilir veya bir yarışma slug'ı.

Bu komut **hiçbir agent çağırmaz** ve hiçbir fikir/değerlendirme dosyasını değiştirmez. Sadece
`durum.md` dosyalarını okur, doğrular ve gerekirse günceller.

## A) Argüman boşsa: genel bakış

1. `yarismalar/` altındaki tüm klasörleri listele (`_sablon` ve `_ornek` hariç). Hiç klasör yoksa "Henüz yarışma yok. Başlamak için: `/yarisma-baslat <slug>`" de ve dur.
2. Her biri için `durum.md`'yi oku (yoksa B-2'deki tarama mantığıyla kaba durumu dosyalardan çıkar
   ve "durum.md yok" diye işaretle).
3. Tek bir tablo göster:
   `Yarışma | Genel durum | Son aşama | Seçilen fikir | Son sentez | Yarım iş | Son güncelleme | Sıradaki adım`
4. Yarım işi olan yarışmaları tablonun altında madde olarak vurgula. Kullanıcı açıkça
   durdurduğunu söylediyse (Karar günlüğünde "durduruldu") bunu da belirt.

## B) Slug verilmişse: doğrulama + onarım

1. `yarismalar/$ARGUMENTS/` yoksa söyle ve dur.
2. **Dosya sisteminden gerçek durumu çıkar:**
   - Aşama 0: `01-brief.md` ve `01-rubrik.md` dolu mu (şablon yorum satırından fazlası var mı)?
   - Kalibrasyon: `01-kalibrasyon.md` dolu mu, Sonuç satırındaki simge ne? (Set "yetersiz veri" diyorsa ⏭.)
   - Ekip: `00-ekip.md` var ve dolu mu?
   - Aşama 1: `02-fikirler/` altında kaç dosya dolu (10 bekleniyor), toplam kaç `### F-` kartı var?
   - Aşama 2: `03-havuz.md` / `04-puanlama.md` / `05-secim.md` dolu mu, seçilen H-ID ne?
   - Aşama 3: `07-sentez-v*.md` dosyalarının en yüksek N'si. `06-degerlendirme/` altındaki (`arsiv/` hariç) her
     raporun **"Değerlendirilen sürüm"** satırını oku (eski raporlarda bu satır yoksa dosyanın
     son değiştirilme zamanını sentez dosyalarınınkiyle karşılaştırarak tahmin et ve
     "tahmini" diye işaretle).
     - Tüm 7 rapor en son karta (en yüksek `07-sentez-vN` veya yoksa `05-secim`) aitse ve
       `07-sentez-v<N+1>` yoksa: **tur yarım değil, moderator bekliyor**.
     - Bazıları güncel karta, bazıları eski karta aitse: **tur yarım**. Hangi rollerin eksik
       olduğunu listele.
   - Arşiv: "Tur geçmişi"ndeki her tur için `06-degerlendirme/arsiv/tur-<T>/` var mı? Yoksa (arşivleme eklenmeden önceki turlar) "arşiv yok" diye not düş, uydurma.
   - Aşama 4: `08-sunum/sunum-plani.md` ve `08-sunum/soru-cevap.md` dolu mu, hangi sentez
     sürümüne dayanıyorlar?
3. `durum.md` ile karşılaştır. Tutarsızlıkları tablo halinde göster:
   `Alan | durum.md diyor | Dosyalar diyor | Düzeltme`.
4. **Dosyalar kazanır.** `durum.md`'yi dosya gerçeğine göre güncelle (yoksa `_sablon/durum.md`'den
   oluştur). Karar günlüğündeki kullanıcı kararlarını SİLME; sadece eksik/yanlış durum alanlarını
   düzelt ve günlüğe "YYYY-AA-GG: /durum ile onarıldı — <ne değişti>" satırı ekle.
5. Kullanıcıya göster: aşama tablosu, (varsa) aktif tur tablosu, düzeltilen tutarsızlıklar ve
   **tek bir net sıradaki adım** (örn. `/fikir-degerlendir $ARGUMENTS cto,juri-uyesi` ile yarım
   turu tamamla).
6. graphify grafiği (`graphify-out/graph.json`) varsa ve son `/hafiza guncelle`'den sonra bu
   yarışmada değişen dosya varsa, bir satırla `/hafiza guncelle` öner. Grafiği durum bilgisi
   için KULLANMA.
