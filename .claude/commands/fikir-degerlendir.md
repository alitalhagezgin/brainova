---
description: 7 değerlendiriciyi (veya sadece seçilen rolleri) paralel çalıştırıp moderator ile sentezler; yarım turu algılar, sentez versiyonunu otomatik artırır.
argument-hint: <slug> [rol1,rol2,...]
---

Argüman: `$ARGUMENTS` — ilk kelime yarışma slug'ı, isteğe bağlı ikinci kelime virgülle ayrılmış
rol listesi (örn. `gediz-2026 cto,juri-uyesi`).

Geçerli roller: `juri-uyesi`, `hedef-kullanici`, `yatirimci`, `cto`, `rakip-arastirmaci`,
`seytanin-avukati`, `regulasyon-etik`. Listede geçersiz bir ad varsa kullanıcıya söyle ve dur.

`yarismalar/<slug>/05-secim.md` yoksa kullanıcıya önce `/fikir-ele <slug>` çalıştırmasını söyle
ve **DUR**.

## Adımlar

1. **Durumu oku.** `yarismalar/<slug>/durum.md`'yi oku (yoksa `/durum <slug>`'daki tarama
   mantığıyla oluştur). Ardından:
   - `07-sentez-v*.md` dosyalarının en yüksek N'sini bul. **Değerlendirilecek kart:** N varsa
     `07-sentez-vN.md`, yoksa `05-secim.md`. **Hedef sentez:** `07-sentez-v<N+1>.md`
     (N yoksa `v1`).
   - `06-degerlendirme/` altındaki her raporun (`arsiv/` alt klasörü hariç) **"Değerlendirilen sürüm"** satırını oku. Güncel
     karta ait olanlar **güncel**, diğerleri **eski**.

2. **Hangi roller çalışacak?**
   - **Rol listesi verildiyse:** sadece o roller çalışır (kısmi tur). Listede olmayan rollerden
     eski olanları kullanıcıya bir satırla bildir ("moderator bunları eski sürüm raporu olarak
     görecek").
   - **Rol listesi verilmediyse ve yarım tur varsa** (bazı roller güncel, bazıları eski):
     AskUserQuestion ile sor — **DUR**, cevapsız ilerleme:
     - "Sadece eksik rolleri çalıştır (önerilen): <eski rollerin listesi>"
     - "Tam tur: 7 rolün hepsini yeniden çalıştır"
     - "Hiç değerlendirici çalıştırma, mevcut raporlarla doğrudan moderator'e geç"
   - **Rol listesi verilmediyse ve yarım tur yoksa:** 7 rolün hepsi çalışır.
   - Seçilen roller boşsa (son seçenek) adım 4'e atla.

3. **durum.md'yi turu başlatacak şekilde güncelle:** "Aktif değerlendirme turu" bölümüne tur
   numarası, değerlendirilen kart, hedef sentez; çalışacak rollerin satırlarını 🔄 yap. Sonra
   seçilen değerlendiricileri **TEK bir mesajda paralel** çağır. Her birine:
   - yarışma slug'ı,
   - değerlendirilecek kart dosyasının adı (örn. `07-sentez-v3.md`),
   - `01-brief.md`, varsa `00-ekip.md` ve bu kartı okuyup kendi `06-degerlendirme/<ad>.md`
     dosyasına CLAUDE.md'deki sabit şablonla yazmasını — ilk satırlara **"Değerlendirilen
     sürüm"** ve **"Tarih"** koymasını — belirt.
   Her değerlendirici döndükçe `durum.md`'deki satırını ✅ + Karar + Puan ile güncelle. Biri hata
   verirse satırını 🔄 bırak, "Not" olarak hatayı yaz ve kullanıcıya bildir.

4. **Moderator.** Tüm seçilen değerlendiriciler tamamlanınca `moderator`'ü çağır: yarışma slug'ı,
   hedef sürüm `v<N+1>`, değerlendirilen kart ve **hangi raporların güncel, hangilerinin eski
   sürüme ait olduğunun listesi**. `07-sentez-v<N+1>.md`'yi yazmasını iste.

5. **Turu arşivle (atlanmaz).** Canlı raporlar bir sonraki turda üzerine yazılır. "Hangi rolün
   eleştirisi fikri nasıl değiştirdi?" sorusu sonradan cevaplanabilsin diye, moderator bitince
   `06-degerlendirme/` altındaki 7 rapor dosyasının **olduğu gibi** birer kopyasını
   `06-degerlendirme/arsiv/tur-<T>/` klasörüne al (T = durum.md'deki tur numarası). Eski sürüme
   ait raporlar da kopyalanır; her biri kendi "Değerlendirilen sürüm" satırını taşır. Klasör
   zaten varsa üzerine yazma, `tur-<T>-b/` kullan. Aynı klasöre kısa bir `_tur.md` yaz: tur
   numarası, tarih, değerlendirilen kart, üretilen sentez (`07-sentez-v<N+1>.md`), bu turda
   çalışan roller ve kısmi/tam tur bilgisi. Canlı dosyalara dokunma.
6. **durum.md'yi kapat:** moderator satırını ✅ yap, Aşama 3 satırını "Son sürüm: v<N+1>" ile
   güncelle, "Tur geçmişi" tablosuna satır ekle (ortalama puan = güncel raporların ortalaması),
   "Arşiv" sütununa `arsiv/tur-<T>/` yaz, "Sıradaki adım"ı yaz (bir tur daha → `/fikir-degerlendir <slug>`, değilse →
   `/sunum-hazirla <slug>`). Karar günlüğüne kısmi/tam tur seçimini ekle.

7. **Kullanıcıya göster:**
   - `Rol | Değerlendirdiği sürüm | Karar | Puan` tablosu (eski raporları işaretle).
   - Moderatörün ortak görüş/çelişki tablosundan 2-3 öne çıkan nokta.
   - Moderatörün **"bir tur daha gerekli mi?"** cevabı ve gerekçesi.
   - Önceki tura göre ortalama puan değişimi (Tur geçmişinden).

8. Cevap "Evet" ise `/fikir-degerlendir <slug>`'ı (gerekirse sadece belirli rollerle) tekrar
   çalıştırabileceğini hatırlat. "Hayır" ise sıradaki adımın `/sunum-hazirla <slug>` olduğunu
   söyle. Yeni sentez oluştuğu için `/hafiza guncelle`'yi bir satırla öner.
