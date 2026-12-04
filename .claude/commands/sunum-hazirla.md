---
description: Son sentez versiyonundan sunum planı + demo senaryosu (sunum-mimari) ve jüri soru-cevap provası (soru-cevap-kocu) üretir.
argument-hint: <slug>
---

Argüman: `$ARGUMENTS`: yarışma slug'ı.

## Ön kontroller

1. `yarismalar/$ARGUMENTS/durum.md`'yi oku (yoksa `/durum $ARGUMENTS` mantığıyla oluştur).
2. `07-sentez-v*.md` dosyalarının en yüksek N'sini bul. **Hiç sentez yoksa** kullanıcıya önce
   `/fikir-degerlendir $ARGUMENTS` çalıştırmasını söyle ve **DUR**.
3. **Tur yarım mı?** durum.md'de aktif bir tur 🔄 durumundaysa, ya da `06-degerlendirme/` (`arsiv/` hariç)
   altındaki raporlar en son sentezden daha yeni bir karta aitse, kullanıcıya söyle ve
   AskUserQuestion ile sor. **DUR**:
   - "Önce turu tamamla (`/fikir-degerlendir $ARGUMENTS`)"
   - "Yine de en son sentez (v<N>) üzerinden sunum hazırla"
4. **Moderatör bir tur daha istemiş mi?** `07-sentez-vN.md`'deki "Bir tur daha gerekli mi?"
   cevabı **Evet** ise gerekçesini göster ve sor (**DUR**):
   - "Bir tur daha değerlendir (önerilen)"
   - "Bu sürümle sunum hazırlığına geç"
5. `08-sunum/` altında dolu dosyalar varsa hangi sentez sürümüne dayandıklarını göster ve
   sor: "Üzerine yaz / iptal". **DUR**.
6. Ekip bağlamı yoksa (dolu bir `00-ekip.md` yoksa) bir satırla
   uyar: "Ekip tanımlanmadan konuşmacı ataması ve prova takvimi genel kalacak.
   `/ekip $ARGUMENTS` ile oluşturabilirsin." Devam etmek için onay isteme, sadece bilgi ver.

## Adımlar

1. durum.md'de Aşama 4 satırını 🔄 yap, "Not" alanına "dayandığı sentez: v<N>" yaz.
2. **PARALEL çağır:** `sunum-mimari` ve `soru-cevap-kocu` agent'larını **TEK bir mesajda**
   çağır. Her birine şunları ver:
   - yarışma slug'ı,
   - son sentez dosyasının adı (`07-sentez-v<N>.md`),
   - geçerli ekip dosyası (`00-ekip.md` / "yok"),
   - kendi çıktı dosyası (`08-sunum/sunum-plani.md` / `08-sunum/soru-cevap.md`).
3. İkisi de tamamlanınca durum.md'de Aşama 4'ü ✅ yap. Karar günlüğüne "sunum planı v<N>
   üzerinden hazırlandı" ekle. "Sıradaki adım" alanına "provalar: sunum-plani.md → bölüm 8"
   yaz.
4. **Tutarlılık kontrolü (sen yap, agent çağırma):** İki dosyayı karşılaştır:
   - soru-cevap-kocu'nun istediği yedek slaytlar sunum planının materyal listesinde var mı?
   - sunum-mimari'nin "soru-cevaba bırakılacak" dediği zayıf noktalar soru bankasında var mı?
   Eksikleri tek bir liste halinde kullanıcıya göster. Dosyaları kendin değiştirme.
5. **Kullanıcıya göster:**
   - Sunum: slayt sayısı, toplam süre / izin verilen süre, ana mesaj, demo anı.
   - Rubrik kapsama: zayıf kalan kriterler.
   - Öldürücü 5 soru (tek satırlık liste).
   - En kritik 3 hazırlık görevi ve ilk provanın tarihi.
   - Tutarlılık kontrolünde bulunan eksikler.
   - Dosya yolları.
6. Kapanışta şunları hatırlat. Fikir sunumdan önce yeniden değerlendirilirse (yeni sentez
   sürümü çıkarsa) `/sunum-hazirla $ARGUMENTS` yeniden çalıştırılmalı. `/hafiza guncelle` ile
   bilgi grafiği güncellenebilir.
