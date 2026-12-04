# Brainova — Yarışma Fikir Motoru

Bu proje, yarışmalar (ideathon, hackathon, inovasyon kampı) için çok-agent'lı bir fikir üretim,
eleme, geliştirme ve sunum hazırlık hattıdır. Tüm çalışma dosya tabanlıdır: her agent kendi
çıktısını bir dosyaya yazar, ana konuşmaya sadece kısa bir özet + dosya yolu döner. Agent'lar
birbirini ÇAĞIRMAZ; orkestrasyon her zaman ana konuşmada (slash komutları aracılığıyla) yapılır.

**Brainova hiçbir yarışmayı çalıştırmaz, sadece fikir üretir, değerlendirir ve sunuma hazırlar.**
Nihai kararı her zaman kullanıcı verir.

## Amaç

Bir yarışma şartnamesinden başlayarak:
1. Şartnameyi ve jüri mantığını analiz etmek (brief + rubrik),
2. Bu yarışmaya katılan ekibin becerilerini ve haksız avantajlarını bağlama katmak (her yarışmada yeniden sorulur),
3. Birbirinden farklı 5 bakış açısıyla çok sayıda fikir üretmek,
4. Bu fikirleri birleştirip jüri gözüyle puanlamak,
5. Kullanıcının seçtiği fikri 7 farklı rolün (jüri, kullanıcı, yatırımcı, CTO, rakip araştırmacı,
   şeytanın avukatı, regülasyon/etik) bakış açısıyla stres testine sokmak,
6. Bir moderatörün bu geri bildirimleri sentezleyip fikri geliştirilmiş bir versiyona taşımasını
   sağlamak — gerekirse birden fazla tur halinde,
7. Son sentezden sunum planı, demo senaryosu ve soru-cevap provası çıkarmak.

## Klasör yapısı

```
referans/
  kazanan-oruntuler.md   (kazanan proje örüntüleri — ilham + kontrol listesi)
graphify-out/            (graphify bilgi grafiği — /hafiza ile üretilir, TÜRETİLMİŞ veridir)
yarismalar/<slug>/
  durum.md               (aşama/tur durumu — her komut okur ve günceller)
  00-kaynak/             (kullanıcının koyduğu şartname ve ekler)
  00-ekip.md             (bu yarışmanın ekibi — brief onayından sonra mülakatla oluşturulur)
  01-brief.md            (yarisma-analisti çıktısı)
  01-rubrik.md           (yarisma-analisti çıktısı)
  01-kalibrasyon-seti.md (yarisma-analisti — geçmiş edisyon projelerinin kör kartları)
  01-kalibrasyon-anahtar.md (yarisma-analisti — gerçek dereceler; SADECE ana konuşma okur)
  01-kalibrasyon-puanlar-{1,2,3}.md (juri-simulatoru KALİBRASYON MODU, 3 paralel çalıştırma)
  01-kalibrasyon.md      (ana konuşma — çift doğruluğu, kriter teşhisi, ağırlık önerisi, sapma notu)
  02-fikirler/
    <agent>.md           (her fikir üreticinin normal modu)
    hibrit-<agent>.md    (her fikir üreticinin hibrit modu)
  03-havuz.md            (kurator çıktısı — birleştirilmiş fikir havuzu, en fazla 20 fikir)
  04-puanlama.md         (juri-simulatoru çıktısı — rubrike göre puanlanmış sıralama)
  05-secim.md            (kullanıcının seçtiği fikir ve notları)
  06-degerlendirme/
    <rol>.md             (7 değerlendiricinin her birinin sabit şablonlu raporu — her turda üzerine yazılır)
    arsiv/tur-<T>/       (tur bitince 7 raporun kopyası + _tur.md — sadece arşiv, agent'lar okumaz)
  07-sentez-v<N>.md      (moderator çıktısı — geliştirilmiş fikir, her tur için yeni versiyon)
  08-sunum/
    sunum-plani.md       (sunum-mimari çıktısı — slayt akışı, demo senaryosu, konuşmacı dağılımı, prova planı)
    soru-cevap.md        (soru-cevap-kocu çıktısı — jüri soru bankası ve hazır cevaplar)
```

Şablonun boş bir kopyası `yarismalar/_sablon/` altında bulunur. Yeni bir yarışma başlatılırken
bu şablon kopyalanır.

## Hafıza katmanları

Brainova üç katmanlı hafıza kullanır. Katmanlar çelişirse **üstteki kazanır**:

1. **Dosya sistemi + `durum.md` (kesin durum).** Hangi aşama bitti, hangi tur yarım, hangi
   değerlendirici hangi sürümü okudu — bunun tek doğruluk kaynağı yarışma klasöründeki
   dosyalar ve `durum.md`'dir. `/durum` komutu ikisini karşılaştırıp tutarsızlıkları düzeltir.
2. **graphify bilgi grafiği (`graphify-out/`, türetilmiş hafıza).** Tüm projenin (yarışmalar,
   referanslar, yarışma ekipleri, agent tanımları) kavram ve ilişki haritası. "Geçmiş yarışmalarda bu riske
   takılan fikir var mı?", "Hangi örüntü hangi yarışmada işe yaradı?" gibi **projeler arası**
   sorular için kullanılır. Çıkarım içerebilir (INFERRED/AMBIGUOUS kenarlar) ve son `/hafiza`
   çalıştırmasından sonraki değişiklikleri bilmez — **durum bilgisi için asla kullanılmaz.**
3. **Claude oturum hafızası.** Kullanıcının tercihleri ve sisteme dair kararlar. Yarışma durumu
   buraya yazılmaz; `durum.md`'ye yazılır.

### durum.md kuralları

- Her slash komutu **başlarken** `yarismalar/<slug>/durum.md`'yi okur (yoksa `_sablon/durum.md`'den
  oluşturur ve mevcut dosyalardan doldurur) ve **biterken** günceller: ilgili aşama satırı, tarih,
  "Son güncelleme / Güncelleyen / Sıradaki adım" alanları.
- Değerlendirme turunda her değerlendirici döndükçe "Aktif değerlendirme turu" tablosundaki
  satırı güncellenir — böylece tur yarıda kesilirse nerede kaldığı bellidir.
- Kullanıcı kararları (brief onayı, seçim, tur kararı, kapsam değişikliği) "Karar günlüğü"ne
  tarihli tek satır olarak eklenir.
- `durum.md`'yi **sadece ana konuşma (komutlar)** yazar; subagent'lar yazmaz.

## Kurallar

- **Dil:** Tüm agent prompt'ları ve tüm çıktılar Türkçe'dir.
- **Dosya üzerinden iletişim:** Her agent kendi aşamasının dosyasını/dosyalarını yazar. Başka
  agent'ın dosyasını okuması gerekiyorsa (örn. kurator, juri-simulatoru, moderator, değerlendiriciler)
  bu açıkça agent tanımında belirtilir; aksi halde agent'lar birbirinin çıktısını OKUMAZ.
- **Fikir üreticiler birbirini okumaz** (normal modda). Sadece HİBRİT MODU'nda, çağrıda bu ifade
  açıkça geçtiğinde, diğer üreticilerin dosyalarını okuyup kaynak ID'lerini belirterek hibrit
  fikir üretirler.
- **Web araştırması yapan agent'lar** (yarisma-analisti, rakip-arastirmaci, problem-avcisi,
  yatirimci) her iddiaya bir link koyar. Kaynak bulamazsa "bulunamadı" yazar, ASLA uydurmaz.
- **Klişe yasağı:** Fikir üreticiler herkesin aklına gelecek bariz/klişe fikirleri üretmez; bu
  klişeler 01-brief.md'de zaten listelenmiştir, onlardan kaçınılır.
- **Kazanan örüntüler referansı:** `referans/kazanan-oruntuler.md`, 606 kazanan hackathon
  projesinden çıkarılmış örüntüleri, "kazanmanın 5 yolu"nu ve bir kontrol listesini içerir.
  Fikir üreticiler, kurator, juri-simulatoru, juri-uyesi, moderator ve sunum-mimari bu dosyayı
  okur. Bu dosyadan **örüntü alınır, proje kopyalanmaz**; brief/rubrik ile çelişirse
  brief/rubrik kazanır.
- **Ekip bağlamı:** Brainova farklı ekipler tarafından kullanılabilsin diye **kalıcı ekip profili
  yoktur**. Ekip her yarışmanın başında (`/yarisma-baslat` brief onayından sonra) yeniden sorulur;
  önceki bir yarışmanın ekibi başlangıç olarak kopyalanıp sadece farklar sorulabilir.
  `yarismalar/<slug>/00-ekip.md` tek kaynaktır ve ekibin
  becerilerini, kaynaklarını, zamanını ve haksız avantajlarını tanımlar.
  - **Okuyanlar:** problem-avcisi, teknoloji-kasifi, analoji-ustasi, is-modeli-mimari, kurator,
    juri-simulatoru, cto, yatirimci, moderator, sunum-mimari, soru-cevap-kocu.
  - **Joker okumaz** — ekip kısıtları en sıra dışı fikirleri baştan budamasın diye.
  - Üreticiler ekip dosyasını **haksız avantaj kaynağı** olarak kullanır (erişim, veri,
    uzmanlık, ilişki), fikirleri ekibin bugünkü becerileriyle **sınırlamaz**. Fizibilite
    filtresi kurator, juri-simulatoru ve cto'dadır.
  - Ekip dosyası yoksa agent'lar bunu "ekip bilgisi yok — genel bir takım varsayıldı" diye
    çıktılarında belirtir, ekip hakkında **uydurma yapmaz**.
  - Ekip dosyaları kişisel bilgi içerir; agent'lar bu bilgileri web aramalarına veya dış
    servislere **göndermez**.
- **Etik sınır:** joker agent'ı dahil hiçbir agent yasa dışı veya etik dışı fikir üretmez.
- **Şeytanın avukatı övgü yapmaz.** Juri-simulatoru kibar olmaz, puanları tablonun tamamına yayar.
- **Jüri kalibrasyonu kördür.** `01-kalibrasyon-anahtar.md`'yi hiçbir agent okumaz; kalibrasyon
  modundaki juri-simulatoru brief'i de okumaz (brief geçmiş kazananları adıyla listeler). Ağırlık
  önerisi sadece "tahmini" ağırlıklara uygulanır ve kullanıcı onaylamadan rubrik değişmez.
- **Kullanıcı onayı olmadan ilerlememe:** `/yarisma-baslat` brief onayı için durur ve ekibi sorar, `/fikir-ele`
  kullanıcının fikir seçimini bekler, `/fikir-degerlendir` yarım tur bulursa nasıl devam
  edileceğini sorar, `/sunum-hazirla` moderatör "bir tur daha gerekli" demişse onay ister.
  Bu durma noktaları atlanmaz.

## Ortak FİKİR KARTI şablonu

Tüm fikir üretici agent'lar (problem-avcisi, teknoloji-kasifi, analoji-ustasi, is-modeli-mimari,
joker) ve kurator, her fikri AŞAĞIDAKI sabit formatta yazar. ID öneki her agent'a özeldir
(PA, TK, AU, İM, JK), kurator aşamasında H-NN olur.

```
### F-<ÖNEK>-<NN>: Başlık

- **Problem:** Kimin, hangi acısı, mümkünse kanıt/link.
- **Çözüm:** 2-3 cümle.
- **Hedef kullanıcı:** Kim, hangi segment.
- **Fark / neden şimdi:** Bu fikir neden şimdi mümkün veya gerekli.
- **Rubrik uyumu:** 01-rubrik.md'deki kriterlerden hangilerine nasıl karşılık geliyor.
- **Yarışma süresinde MVP:** Somut, demo edilebilir bir kapsam (ne gösterilecek).
- **Tek cümle:** "X için Y" formatında veya tek cümlelik bir "vay" olarak fikir.
- **Demo anı:** Sunumda jüriye "dur, bunu tekrar göster" dedirtecek tek an.
- **Kazanma yolu:** referans/kazanan-oruntuler.md'deki 5 yoldan hangileri (hedef 2-3) + hedeflenen ödül/kategori.
- **Ekip avantajı:** Ekip dosyasındaki (00-ekip.md) hangi beceri/erişim/ilişki bu fikri bu ekip için güçlü kılıyor (yoksa "—"; joker bu satırı "—" bırakır).
- **En büyük risk:** Tek cümle.
```

Agent'a özgü ek satırlar (örn. teknoloji-kasifi'nin "bu teknoloji olmadan neden olmaz" sorusu,
analoji-ustasi'nin "İlham: sektör/mekanizma" satırı, joker'in "Kullanılan teknik" ve
"Uygulanabilir çekirdek" satırları) bu karta EKLENİR, çıkarılmaz.

## Değerlendirme raporu şablonu (06-degerlendirme/<rol>.md)

```
**Değerlendirilen sürüm:** 05-secim.md | 07-sentez-v<N>.md
**Tarih:** YYYY-AA-GG

## Karar
Güçlü / Şartlı / Zayıf

## En güçlü 3 yön
1. ...
2. ...
3. ...

## En kritik 3 sorun
1. ...
2. ...
3. ...

## Somut iyileştirme önerileri
- ...

## Cevaplanması gereken sorular
- ...

## Puan
X/10 — gerekçe
```

İlk iki satır (`Değerlendirilen sürüm`, `Tarih`) zorunludur: `/durum` ve moderator bir raporun
güncel karta mı yoksa eski bir sürüme mi ait olduğunu buradan anlar.

Her tur sonunda `/fikir-degerlendir` canlı raporların kopyasını `06-degerlendirme/arsiv/tur-<T>/`'ye alır;
moderator sentezin değişiklik tablosunda her değişikliğin **kaynak rolünü** yazar. Böylece hangi
rolün eleştirisinin fikri gerçekten değiştirdiği sonradan izlenebilir. Arşivi hiçbir agent okumaz.

## Komut listesi

| Komut | Ne yapar |
|---|---|
| `/yarisma-baslat <slug>` | Yarışma klasörünü şablondan oluşturur, şartnameyi analiz ettirir, jüri kalibrasyonunu yapar, brief + ağırlık onayı için durur, onaydan sonra ekibi sorar. |
| `/ekip <slug>` | Yarışmanın ekibini (`00-ekip.md`) mülakatla oluşturur/günceller; önceki bir yarışmanın ekibinden başlanabilir. `/yarisma-baslat` bunu brief onayından sonra kendisi çalıştırır. |
| `/fikir-uret <slug>` | 5 fikir üreticiyi paralel, sonra hibrit modda paralel çalıştırır. |
| `/fikir-ele <slug>` | kurator + juri-simulatoru çalıştırır, kullanıcıdan seçim ister. |
| `/fikir-degerlendir <slug> [rol1,rol2,…]` | 7 değerlendiriciyi (veya sadece verilen rolleri) paralel, sonra moderator'ü çalıştırır; yarım turu algılar; sentez versiyonunu artırır. |
| `/sunum-hazirla <slug>` | Son sentezden sunum planı + demo senaryosu (sunum-mimari) ve soru-cevap provası (soru-cevap-kocu) üretir. |
| `/durum [slug]` | Argümansız: tüm yarışmaların özet durumu. Slug ile: durum.md'yi dosyalarla karşılaştırır, tutarsızlığı düzeltir, sıradaki adımı söyler. |
| `/hafiza [guncelle \| "soru"]` | graphify ile proje bilgi grafiğini günceller veya grafiğe soru sorar. |

## Agent listesi

| # | Agent | Önek | Aşama |
|---|---|---|---|
| 1 | yarisma-analisti | — | 0 |
| 2 | problem-avcisi | PA | 1 |
| 3 | teknoloji-kasifi | TK | 1 |
| 4 | analoji-ustasi | AU | 1 |
| 5 | is-modeli-mimari | İM | 1 |
| 6 | joker | JK | 1 |
| 7 | kurator | H | 2 |
| 8 | juri-simulatoru | — | 2 |
| 9 | juri-uyesi | — | 3 |
| 10 | hedef-kullanici | — | 3 |
| 11 | yatirimci | — | 3 |
| 12 | cto | — | 3 |
| 13 | rakip-arastirmaci | — | 3 |
| 14 | seytanin-avukati | — | 3 |
| 15 | regulasyon-etik | — | 3 |
| 16 | moderator | — | 3 (sentez) |
| 17 | sunum-mimari | — | 4 |
| 18 | soru-cevap-kocu | — | 4 |
