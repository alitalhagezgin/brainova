---
description: Yeni bir yarışma için klasör yapısını oluşturur, brief/rubrik analizini ve jüri kalibrasyonunu yapar, onaydan sonra ekibi sorar.
argument-hint: <slug>
---

Argüman: `$ARGUMENTS` — yarışma slug'ı (örn. `teknofest-2026`). Slug boşsa kullanıcıdan iste ve dur.

## Durum takibi

- **Başlarken:** Klasör kopyalandıktan sonra `yarismalar/$ARGUMENTS/durum.md`'yi oku; başlığındaki
  `<slug>`'ı gerçek slug ile değiştir. Aşama 0 satırını 🔄 yap.
- **Şartname bekleniyorsa:** "Sıradaki adım: şartnameyi 00-kaynak/'a koy ve `/yarisma-baslat
  $ARGUMENTS`'ı tekrar çalıştır" yaz.
- **Brief üretilince:** Aşama 0 satırını ⏸ (onay bekliyor) yap.
- **Kalibrasyon bitince:** K satırını sonuç simgesi ve çift doğruluğuyla güncelle (örn.
  "🟡 %62, 13 çift"); yetersiz veride ⏭ + "veri yok".
- **Kullanıcı onaylayınca:** Aşama 0 satırını ✅ yap, Karar günlüğüne "brief onaylandı (+ varsa
  değişiklikler)" ve ağırlık kararını ("rubrik ağırlıkları: kalibrasyon önerisi uygulandı /
  korundu / elle değiştirildi") ekle. Ardından ekip mülakatına geç (adım 8).
- **Ekip mülakatı bitince:** Sıradaki adım: `/fikir-uret $ARGUMENTS`.

## Adımlar

1. `yarismalar/$ARGUMENTS/` klasörü yoksa, `yarismalar/_sablon/` altındaki boş yapıyı bu klasöre
   kopyala (tüm alt klasörler: `00-kaynak/`, `02-fikirler/`, `06-degerlendirme/` ve boş
   `01-brief.md`, `01-rubrik.md` vb. placeholder dosyalar dahil).
2. `yarismalar/$ARGUMENTS/00-kaynak/` klasörünün içeriğini kontrol et.
   - **Eğer boşsa:** Kullanıcıya şartname dosyasını (PDF, metin, link) `00-kaynak/` klasörüne
     koymasını söyle ve **DUR**. İlerleme.
   - **Eğer doluysa:** devam et.
3. `yarisma-analisti` subagent'ını şu bilgiyle çağır: yarışma slug'ı `$ARGUMENTS`,
   `yarismalar/$ARGUMENTS/00-kaynak/` içeriğini okuyup `01-brief.md`, `01-rubrik.md`,
   `01-kalibrasyon-seti.md` ve `01-kalibrasyon-anahtar.md` üretmesini iste.
4. **Kör puanlama.** `01-kalibrasyon-seti.md` "yetersiz veri" diyorsa adım 6'ya geç (K satırı ⏭).
   Değilse `juri-simulatoru`'nu **3 kez, TEK bir mesajda paralel** çağır. Her çağrıda
   **"KALİBRASYON MODU"** ifadesi, slug ve ayrı çıktı yolu olsun:
   `01-kalibrasyon-puanlar-1.md`, `-2.md`, `-3.md`. (Tek çalıştırmada puanlar oynar; az çiftte
   tek bir puan sonucu çevirebilir, bu yüzden ortalama alınır.) Çağrıya anahtar dosyasından veya
   brief'ten hiçbir bilgi koyma.
5. **Kalibrasyon hesabı (sen yap, agent çağırma).** Üç puan dosyasını
   `01-kalibrasyon-anahtar.md` ile birleştir ve aşağıdaki "Kalibrasyon hesabı" kurallarıyla
   `01-kalibrasyon.md`'yi yaz.
6. Ana konuşmada kullanıcıya göster:
   - Brief özeti (özet, tema/alt temalar, düzenleyenin gizli gündemi, kırmızı çizgiler).
   - Herkesin aklına gelecek 5 klişe fikir listesi.
   - **Kalibrasyon özeti:** sonuç simgesi + çift doğruluğu + güven düzeyi; ayrıştıran ve ters
     çalışan kriterler; sapma notu (1-2 cümle). Varsa ağırlık önerisini mevcut ağırlıklarla yan
     yana tablo olarak ve önerinin çift doğruluğunu nasıl değiştirdiğini göster.
   - Açık sorular listesi.
7. Onayı iste ve **DUR**. Kullanıcı cevap vermeden sıradaki aşamaya geçme.
   - Ağırlık önerisi **varsa** AskUserQuestion ile sor: "Önerilen ağırlıkları uygula" / "Mevcut
     ağırlıkları koru" / "Ağırlıkları kendim belirleyeyim". Uygulanırsa `01-rubrik.md`'de
     ağırlıkları değiştir, "Kaynak" sütununa "kalibrasyonla düzeltildi (eski: %X)" ekle ve
     `01-kalibrasyon.md`'de "Karar" satırını doldur.
   - Ayrıca sor: **"Brief'i onaylıyor musun? (Onaylarsan ekibi tanımlayıp fikir üretimine
     geçeceğiz. Açık sorulara cevap verirsen brief'i güncelleyebilirim.)"**
8. **Ekip mülakatı (atlanmaz).** Kullanıcı brief'i onayladığında (bu konuşmada veya sonraki bir
   mesajda) durum.md'yi güncelle ve hemen `.claude/commands/ekip.md`'deki akışı bu slug için
   çalıştır (adım 1'deki slug kontrolü hariç). Brainova'da kalıcı ekip profili yoktur: ekip her
   yarışmada yeniden sorulur, önceki bir yarışmanın ekibinden başlanabilir. Kullanıcı açıkça
   "ekipsiz devam" derse E satırını "atlandı" notuyla ⏭ yap, karar günlüğüne yaz ve
   `/fikir-uret $ARGUMENTS`'ı öner.

## Kalibrasyon hesabı

Amaç: jüri simülatörü + rubrik, geçmiş edisyonlarda gerçek jürinin verdiği sıralamayı ne kadar
yeniden üretiyor? Veri azdır, sonucu kesin hüküm değil **uyarı** olarak sun.

0. **Ortalama:** Her kartın her kriter puanını 3 çalıştırmanın ortalaması olarak al, ağırlıklı
   toplamı bu ortalamalardan hesapla. Aşağıdaki tüm ölçümler ortalama puanlarla yapılır. Ayrıca
   çift doğruluğunu her çalıştırma için ayrı hesapla ve **aralık** olarak raporla (örn.
   "ortalama %78, çalıştırmalar %67-83"). Çalıştırmalar arasında sonucu değiştiren çiftleri
   "kararsız çift" olarak işaretle.
1. **Derece sırası:** 1. > 2. > 3. > mansiyon/özel ödül > finalist > katılımcı.
2. **Çiftler:** Yalnızca **aynı grup** (edisyon + kategori) içindeki, sonucu farklı her kart
   çifti. Farklı edisyonları birbiriyle karşılaştırma.
3. **Çift doğruluğu** = (daha iyi dereceli kartın daha yüksek ağırlıklı toplam aldığı çift sayısı
   + eşitlikler × 0,5) / toplam çift. Kazanan (1-3) ile dereceye girmeyen (finalist/katılımcı)
   arasındaki çiftlerin doğruluğunu ayrıca raporla; bu çift yoksa "negatif örnek yok — sadece
   kazananların kendi arasındaki sıra test edildi" yaz.
4. **Sonuç:** toplam çift < 3 → ⚪ yetersiz veri. Aksi halde ✅ kalibre (≥ %75) · 🟡 şüpheli
   (%50-75) · ❌ güvenilmez (< %50). **Güven:** < 6 çift düşük, 6-15 orta, > 15 yüksek.
5. **Kriter teşhisi:** Her kriter için aynı çiftlerde, sadece o kriterin puanına göre doğruluk.
   Etiket: **ayrıştırıcı** (≥ %65), **nötr** (%50-65), **ters** (< %50), **ölçülemedi** (puanların
   çoğu "bilgi yok" ile 3).
6. **Ağırlık önerisi** — yalnızca sonuç 🟡/❌ ise veya en az bir kriter "ters" ise:
   - Sadece "Kaynak" sütununda **tahmini** yazan kriterlerin ağırlığı değişir. Şartnamede açıkça
     verilmiş ağırlıklara dokunma.
   - Ters kriterlerden 5-10 puan al, ayrıştırıcı kriterlere doğrulukları oranında dağıt.
     Kriter başına değişim en fazla ±10 puan, hiçbir kriter %5'in altına inmez, toplam %100.
   - Önerilen ağırlıklarla toplamları yeniden hesapla ve çift doğruluğunu yeniden ölç. Öneri en
     az bir çifti düzeltmiyorsa öneri yapma ("ağırlık değişikliği fayda sağlamadı" yaz).
   - Veri az olduğu için aşırı uyum riskini öneride açıkça belirt.
7. **Sapma notu (2-4 cümle):** Simülatör gerçek jüriden hangi yönde sapıyor? (örn. "özgünlüğü
   abartıp uygulanabilirliği küçümsüyor"; "gerçek jüri somut prototipi olan projeleri
   ödüllendirmiş"). Yanlış sıralanan çiftlerin gerekçelerinden çıkar. Bu not normal modda
   jüri simülatörüne verilir.
8. `01-kalibrasyon.md` başlıkları: **Sonuç** (simge, ortalama çift doğruluğu + çalıştırma aralığı ve kararsız çiftler, kazanan-kazanmayan
   doğruluğu, güven, çift/kart/grup sayısı) · **Çift tablosu** (`Grup | Daha iyi | Daha kötü |
   Toplamlar | Doğru mu`) · **Kriter teşhisi** · **Ağırlık önerisi** (veya "öneri yok") ·
   **Sapma notu** · **Karar** (kullanıcı onayından sonra doldurulur) · **Sınırlar** (bilgi
   düzeyi düşük kart sayısı, negatif örnek olup olmadığı).
