---
description: 5 fikir üreticiyi paralel çalıştırır, sonra hepsini hibrit modda tekrar paralel çalıştırır.
argument-hint: <slug>
---

Argüman: `$ARGUMENTS` — yarışma slug'ı. `yarismalar/$ARGUMENTS/01-brief.md` ve `01-rubrik.md`
yoksa kullanıcıya önce `/yarisma-baslat $ARGUMENTS` çalıştırmasını söyle ve dur.

## Durum ve ekip kontrolü

1. `yarismalar/$ARGUMENTS/durum.md`'yi oku (yoksa `/durum $ARGUMENTS` mantığıyla oluştur).
   Aşama 0 ✅ değilse (brief onaylanmamışsa) kullanıcıya söyle ve **DUR**.
2. `02-fikirler/` altında zaten dolu dosyalar varsa üzerine yazmadan önce kullanıcıya sor
   (yeniden üret / iptal) ve **DUR**.
3. **Ekip bağlamı:** `yarismalar/$ARGUMENTS/00-ekip.md` yoksa veya şablon halindeyse ve durum.md'de
   E satırı "atlandı" değilse AskUserQuestion ile sor:
   - "Önce ekibi tanımla (önerilen)" → `/ekip $ARGUMENTS` akışını çalıştır, sonra buraya dön
   - "Genel bir takım varsayımıyla devam et"
   Cevapsız ilerleme. (Kalıcı ekip profili yoktur; ekip her yarışmada `00-ekip.md`'de tanımlanır.)
4. Aşama 1 satırını 🔄 yap. Üreticilere çağrıda ekip dosyasının geçerli olup olmadığını
   (`00-ekip.md` / "yok") belirt. Joker'e ekip dosyası verme.
5. Bitince Aşama 1 satırını ✅ + toplam fikir sayısıyla güncelle; sıradaki adım
   `/fikir-ele $ARGUMENTS`.

## Adımlar

1. **Normal mod — PARALEL çağır:** `problem-avcisi`, `teknoloji-kasifi`, `analoji-ustasi`,
   `is-modeli-mimari`, `joker` subagent'larının BEŞİNİ de TEK bir mesajda, birbirine bağımlı
   olmadıkları için paralel olarak çağır. Her birine yarışma slug'ı `$ARGUMENTS`'ı ve normal
   modda çalışmalarını belirt (01-brief.md + 01-rubrik.md oku, 02-fikirler/<kendi-adı>.md'ye yaz).
2. Beşi de tamamlanana kadar bekle.
3. **Hibrit mod — PARALEL çağır:** Aynı 5 subagent'ı, çağrıda açıkça **"HİBRİT MODU"** ifadesini
   geçirerek, yine TEK bir mesajda paralel çağır. Bu sefer `02-fikirler/` altındaki diğer
   üreticilerin dosyalarını okuyup hibrit-<kendi-adı>.md dosyasına yazmalarını iste.
4. Beşi de tamamlanana kadar bekle.
5. `yarismalar/$ARGUMENTS/02-fikirler/` altındaki tüm dosyaları say (normal + hibrit, 10 dosya
   olmalı) ve kullanıcıya göster:
   - Toplam üretilen fikir sayısı (normal + hibrit).
   - Her dosyadaki fikir başlıklarının tek satırlık listesi (ID: Başlık formatında).
6. Kullanıcıya bir sonraki adımın `/fikir-ele $ARGUMENTS` olduğunu hatırlat.
