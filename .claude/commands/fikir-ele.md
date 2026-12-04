---
description: Fikirleri birleştirir (kurator), rubrike göre puanlar (juri-simulatoru) ve kullanıcının seçimini 05-secim.md'ye kaydeder.
argument-hint: <slug>
---

Argüman: `$ARGUMENTS` — yarışma slug'ı. `yarismalar/$ARGUMENTS/02-fikirler/` boşsa kullanıcıya
önce `/fikir-uret $ARGUMENTS` çalıştırmasını söyle ve dur.

## Durum takibi

- **Başlarken:** `yarismalar/$ARGUMENTS/durum.md`'yi oku (yoksa oluştur). Aşama 1 ✅ değilse
  kullanıcıya söyle ve dur. Aşama 2 satırını 🔄 yap.
- **Puanlama bitip seçim beklenirken:** Aşama 2 satırını ⏸ yap.
- **Seçim yapılınca:** Aşama 2 satırını ✅ + "Seçilen: H-NN" yap, Karar günlüğüne seçimi ve
  kullanıcı notlarının özetini ekle. Sıradaki adım: `/fikir-degerlendir $ARGUMENTS`.
- Kurator ve juri-simulatoru'na çağrıda hangi ekip dosyasının geçerli olduğunu belirt.

## Adımlar

1. `kurator` subagent'ını çağır: yarışma slug'ı `$ARGUMENTS`, `02-fikirler/` altındaki tüm
   dosyaları okuyup `03-havuz.md`'ye en fazla 20 fikirlik birleştirilmiş havuzu yazmasını iste.
2. Tamamlanınca `juri-simulatoru` subagent'ını çağır: yarışma slug'ı `$ARGUMENTS`, `03-havuz.md`'yi
   `01-rubrik.md`'ye göre puanlayıp `04-puanlama.md`'ye yazmasını iste.
3. `04-puanlama.md`'den ilk 5 fikri ana konuşmada tablo halinde göster: `H-ID | Başlık |
   Ağırlıklı Toplam | Sıra`. Tablonun üstüne kalibrasyon durumunu tek satırla yaz
   (`01-kalibrasyon.md` → Sonuç). Sonuç ❌ ise uyar: "Jüri simülatörü geçmiş edisyonlarda gerçek
   jürinin sıralamasını tutturamadı; bu sıralamayı kesin değil, kaba bir eleme olarak kullan."
   Kalibrasyon yapılmadıysa "kalibrasyon yok — puanlar doğrulanmadı" yaz.
4. AskUserQuestion veya düz soru ile kullanıcıya sor: **"Hangi fikri (H-ID) seçiyorsun? Varsa
   notlarını/değişiklik isteklerini de ekle."** Kullanıcı cevap vermeden İLERLEME.
5. Kullanıcının cevabını aldıktan sonra `yarismalar/$ARGUMENTS/05-secim.md` dosyasına şunu yaz:
   - Seçilen fikrin tam kartı (03-havuz.md'den kopyala).
   - Kullanıcının notları/değişiklik istekleri (varsa).
   - Seçim tarihi.
6. Kullanıcıya dosya yolunu göster ve bir sonraki adımın `/fikir-degerlendir $ARGUMENTS`
   olduğunu hatırlat.
