---
description: Bir yarışmanın ekip bağlamını (00-ekip.md) mülakatla oluşturur veya günceller. Önceki bir yarışmanın ekibinden başlanabilir. /yarisma-baslat brief onayından sonra bu akışı otomatik çalıştırır.
argument-hint: <slug>
---

Argüman: `$ARGUMENTS` — yarışma slug'ı.

Brainova'da **kalıcı ekip profili yoktur**. Sistem farklı ekipler tarafından kullanılabilsin ve
ekip yarışmadan yarışmaya değişebilsin diye ekip **her yarışmada yeniden** tanımlanır.
Tek kaynak `yarismalar/<slug>/00-ekip.md`'dir.

Bu komut **hiçbir subagent çağırmaz**. Mülakatı ana konuşmada sen yaparsın. Ekip dosyaları kişisel
bilgi içerir: bu bilgileri hiçbir web aramasına, URL'ye veya dış servise koyma.

## Genel mülakat kuralları

- Soruları **bloklar halinde** sor: her blokta en fazla 5-6 soru, tek mesajda. Cevabı bekle
  (**DUR**), sonra bir sonraki bloğa geç.
- Seçenekli sorularda (başlangıç noktası, risk iştahı, hedef) AskUserQuestion kullan; açık uçlu
  sorularda düz metinle sor.
- Kullanıcı bir soruyu atlarsa alana "—" yaz, **asla tahminle doldurma**.
- Kullanıcı "şimdilik bu kadar" derse o ana kadarki cevapları kaydet, "Doldurma düzeyi"ni 🟡 yap ve
  hangi bölümlerin eksik kaldığını söyle.
- Her bloktan sonra dosyayı hemen güncelle (mülakat yarıda kalırsa veri kaybolmasın).

## Adımlar

1. **Slug kontrolü.** `$ARGUMENTS` boşsa `yarismalar/` altındaki yarışmaları (`_sablon` hariç)
   listele, hangisi için olduğunu sor ve **DUR**. `yarismalar/$ARGUMENTS/` yoksa söyle ve dur.
   `durum.md`'yi oku; "E — Ekip bağlamı" satırını 🔄 yap.
2. **Mevcut dosya.** `00-ekip.md` doluysa (DURUM: ŞABLON değilse) 5-6 satırlık özetini göster ve
   AskUserQuestion ile sor: "Hangi bölümü güncelleyelim?" (Kadro ve beceriler / Zaman ve kaynaklar
   / Haksız avantajlar / Hedef ve strateji). Sadece seçilen bölümün mülakatını yap, adım 6'ya geç.
3. **Başlangıç noktası.** `00-ekip.md` şablon halindeyse, diğer yarışmalarda dolu `00-ekip.md`
   olup olmadığına bak.
   - **Varsa** AskUserQuestion ile sor: "Önceki bir yarışmanın ekibinden başla: `<slug>`" (her biri
     için bir seçenek, en fazla 3, en yenisi önce) / "Sıfırdan başla". Kopyadan başlanırsa 1-3.
     bölümleri (kimlik, kadro, beceri matrisi) ve kaynakları kopyala, 4. (zaman), 6. (haksız
     avantajlar) ve 7. (hedef) bölümleri **şablona sıfırla** (bunlar yarışmaya özeldir).
     "Başlangıç noktası" alanına kaynağı yaz. Sonra mülakatta kopyalanan bölümler için sadece
     **"Bu yarışmada ne değişti?"** diye sor (katılmayan üye, yeni üye, yeni beceri, rol değişimi).
   - **Yoksa** `yarismalar/_sablon/00-ekip.md`'den başla (dosya yoksa kopyala).
4. `01-brief.md` doluysa oku: tema, takvim ve düzenleyen kurumu soruları kişiselleştirmek ve
   çıkar çatışması kontrolü için kullan.
5. **Mülakat blokları** (kopyadan başlandıysa 1-2. bloklar "ne değişti?" sorusuna iner):
   1. **Kimlik ve kadro:** ekip adı, kurum, kaç kişi, ne zamandır birlikte; bu yarışmaya kim
      katılıyor, kimin rolü ne, sunumu ve demoyu kim yapacak, dış destek var mı.
   2. **Üyeler:** her üye için (tek mesajda bir üye) eğitim/meslek, alan uzmanlığı, en güçlü 3
      beceri, zayıf alanlar, sunum rahatlığı, ayırabileceği süre, ağı.
   3. **Beceri matrisi:** üye cevaplarından matrisi **sen önerilen seviyelerle doldur**, tabloyu
      göster ve "düzeltmek istediğin seviye var mı?" diye sor. Kör noktaları hesapla.
   4. **Zaman ve kaynaklar:** brief'teki takvime göre dönem dönem ekip-saat, kritik çakışmalar;
      donanım, yazılım/API kredisi, veri (+ KVKK), mekân, bütçe, yeniden kullanılabilir kod.
   5. **Haksız avantajlar (bu temaya göre):** saha/kullanıcı erişimi, kurumla/sektörle ilişki,
      özel veri, derin uzmanlık, hazır varlıklar, hikâye. Kullanıcının aklına gelmeyebilir: üye
      cevaplarından çıkardığın olası avantajları **soru olarak** öner ("X'in enerji sektöründeki
      3 yılı saha erişimi sağlıyor mu?"). **Çıkar çatışması:** ekipten biri düzenleyen kurumla
      bağlantılıysa brief/şartnamede buna dair kuralı bul ve kullanıcıya göster.
   6. **Hedef, strateji, kısıtlar:** ana hedef; risk iştahı (AskUserQuestion: 🛡 güvenli /
      ⚖ dengeli / 🚀 cesur); kaçınılacak fikir türleri; mutlaka kullanılacak avantaj; etik/kurumsal
      kısıtlar; IP tercihi.
6. Dosyanın başındaki `DURUM: ŞABLON` yorumunu kaldır, tarihi ve "Doldurma düzeyi"ni güncelle.
   `durum.md`'de E satırını ✅ (veya eksikse 🟡) yap, "Not" alanına risk iştahını yaz. Karar
   günlüğüne "ekip bağlamı oluşturuldu/güncellendi: kaynak=<sıfırdan|slug>, hedef=<…>, risk
   iştahı=<…>" ekle.
7. Kullanıcıya özet göster: üye sayısı, en güçlü 3 alan, kör noktalar, en değerli 2-3 haksız
   avantaj, risk iştahı. Sıradaki adım: Aşama 1 başlamadıysa `/fikir-uret $ARGUMENTS`; fikirler
   zaten üretildiyse "yeni ekip bağlamı fikir üretimini etkileyebilir — istersen
   `/fikir-uret $ARGUMENTS` ile yeniden üretebilirsin".
