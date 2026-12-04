# Kazanan Örüntüler Referansı

> **Kaynak:** Ved Thakar, "The Hackathon Winners Playbook: Patterns From 600+ Winning Projects"
> (Notion, 2026): https://app.notion.com/p/The-Hackathon-Winners-Playbook-Patterns-From-600-Winning-Projects-e5c1c82b9ed6827ea556013027079c50
> 18 büyük Kuzey Amerika hackathon'unda (Hack the North, TreeHacks, Cal Hacks, PennApps, HackMIT,
> LA Hacks vb.) Devpost'taki **606 kazanan projenin** anahtar kelimeyle etiketlenmesine dayanır.
> Sayılar yaklaşıktır, bir proje birden fazla kategoriye girebilir.
>
> **Bu dosya bir ilham ve kontrol listesidir, kural değildir.** Asıl ölçüt her zaman
> `01-rubrik.md` ve `01-brief.md`'dir. Bu dosya ile brief çelişirse brief kazanır.

## 0. Uyarlama notu (önce bunu oku)

Veri, **öğrenci hackathon'larından** (24-36 saat, kod + canlı demo, çok sayıda sponsor ödülü)
gelir. Brainova'nın yarışmalarının çoğu ise **kurumsal ideathon / inovasyon kampı** formatındadır
(sunum ağırlıklı, tek kurum, kurumun kendi problemi). Bu yüzden:

| Hackathon bulgusu | Ideathon / kurumsal kampa uyarlaması |
|---|---|
| Donanım büyük ödülleri alıyor | "Elle tutulur kanıt" kazanır: fiziksel prototip, sahadan fotoğraf/video, gerçek veriyle çalışan mini demo, tıklanabilir maket. |
| Sponsor ödülünü hedefle | Düzenleyen kurumun **stratejik önceliğini / özel kategorisini** hedefle (örn. kurumun yıllık raporundaki hedefler, özel ödüller, "en iyi sosyal etki" gibi kategoriler). |
| Sahnede canlı demo anı | Sunumdaki **tek bir "dur, bunu tekrar göster" anı**: canlı hesaplama, önce/sonra karşılaştırması, gerçek bir kullanıcının 20 saniyelik videosu. |
| Sıradan teknoloji yığını yeterli | Teknoloji seçimi farklılaştırıcı değildir; fikir, kullanıcı ve demo farklılaştırır. |

`01-brief.md`'deki **Yarışma tipi** satırına bakarak hangi sütunun geçerli olduğuna karar ver.

## 1. Kazananların dağılımı (606 proje)

| Kategori | Pay |
|---|---|
| AI agent / tarayıcı otomasyonu / MCP | ~%31 |
| Sesli AI | ~%22 |
| 3D / AR / VR / mekânsal | ~%21 |
| Eğitim | ~%17 |
| Sağlık / tıp / yaşlı bakımı | ~%15 |
| Bilgisayarlı görü | ~%14 |
| Donanım / robotik | ~%13 |
| Erişilebilirlik | ~%6 |
| Akıllı gözlük / giyilebilir | ~%4 |

- **Genel ilk 3 / büyük ödül alan 46 projede** birinci kategori donanım/robotik (15/46), sonra
  agent'lar (12) ve bilgisayarlı görü (10). Donanım tüm kazananların ~%13'ü ama büyük ödüllerin
  ~1/3'ü.
- **En sık kullanılan teknolojiler:** Python, React, TypeScript, Gemini, FastAPI, Next.js, OpenAI,
  Claude, ElevenLabs, Supabase, MongoDB. → **Sıkıcı yığın sorun değil.**
- **Kazananların çoğu ana ödülü değil, sponsor/özel ödülü kazanır.** Bir ödülü bilerek hedefle.

**Sonuç:** "AI agent" artık en kalabalık şerit; tek başına "X yapan bir agent" fark yaratmaz,
**keskin bir bükülme** (şaşırtıcı arayüz veya çok spesifik, acı veren bir iş) gerekir.

## 2. Sekiz kazanan örüntü

1. **Erişilebilirlik + fiziksel ürün → büyük ödül.** Zor problemi olan tek, somut bir kullanıcı +
   jüriye eline verilebilecek bir cihaz + duygusal demo. (Örn. görme engelliler için mevcut
   cihazların ~1/20 maliyetinde akıllı baston; tekerlekli sandalye rotaları; otizmli bireyler
   için ses uyarlayan kulaklık.) *Neden:* jüri problemi 5 saniyede hisseder, fiziksel ürün
   gerçekten yapıldığını kanıtlar.
2. **Dramatik bir şey yapan donanım.** Salondaki herkesin izlediği fiziksel bir an (örn. boğulmayı
   algılayıp şamandıra fırlatan sistem). *Neden:* sahnede hareket eden bir robot her sunumu yener.
3. **AI agent, ama keskin bir bükülmeyle.** Tanıdık bir uygulamayı arayüz yapmak (Mac'ini
   FaceTime ile arayıp yönetmek) veya çok spesifik bir işi devralmak (güvenlik açığı bulup düzelten
   agent'lar, kodlama agent'ının neden başarısız olduğunu teşhis eden kayıt aracı, senin yerine
   telefonla randevu alan agent). Geliştiriciye yönelik agent'lar (debug, güvenlik, DevOps)
   yatırımcı/startup ödüllerini topluyor.
4. **Arayüz olarak ses.** Ses, demoyu canlı hissettirir; sesli AI sponsor ödülleri en kolay
   hedeflenenler arasında.
5. **3D, AR ve mekânsal.** Kazananların ~%21'i; Gaussian splatting gibi yeni teknikler henüz
   nadir → açık şerit. ("Cerrahi için Cursor" bu örüntüden çıkan bir büyük ödül.)
6. **AI video, avatar ve klonlar.** Kazananlar arasında nadir ama tuttuğunda büyük kazanıyor;
   gerçek zamanlı video avatarlar neredeyse hiç yok → açık şerit.
7. **Herhangi bir kamerada bilgisayarlı görü.** "Zaten sahip olduğun kamera" = sıfır donanım
   maliyeti + anında canlı demo.
8. **Derin teknik derinlik.** Gerçekten zor bir şeyi (matematik, sistemler) yapıp **basitçe
   anlatmak**.

## 3. Kazanmanın 5 yolu

| # | Yol | Ne demek |
|---|---|---|
| 1 | **Derin etki** | Zor problemi olan tek, gerçek bir insan. |
| 2 | **Derin "vay" anı** | Salonun hatırlayacağı tek bir an. |
| 3 | **Derin teknik** | Zor matematik/sistem, basitçe anlatılmış. |
| 4 | **Ödül avcılığı** | Tek bir sponsorun/özel kategorinin API'sine veya hedefine özel kurgu. |
| 5 | **Girişime hazır** | Net müşterisi olan gerçek bir iş. |

**En güçlü projeler bu yollardan 2-3'ünü üst üste bindirir.** Tek yola dayanan fikir kırılgandır.

## 4. Kopyalamadan nasıl kullanılır (Brainova kuralı)

1. **Proje değil örüntü seç.** "Erişilebilirlik + donanım" bir örüntüdür; "akıllı baston"
   başkasının projesidir. Bu dosyadaki örnek projeler **asla** fikir olarak önerilmez.
2. **Kendi kullanıcını bul.** Bu yarışmanın paydaşları arasında zor problemi olan somut kişiden
   başla.
3. **İki örüntüyü birleştir.** Ses + donanım, agent + 3D, görü + erişilebilirlik. Kesişimler daha
   az kalabalıktır.
4. **Önce tek cümleyi yaz.** "X için Y" ("cerrahi için Cursor", "notların için tahmin piyasası")
   veya tek cümlelik bir "vay" olarak çalışmıyorsa fikri yeniden düşün.
5. **Kod yazmadan önce ödülünü seç.** Ödül listesine bak, 1-2 tanesine doğru inşa et.
6. **Önce demo anını tasarla.** Jüriye "dur, bunu tekrar göster" dedirtecek an ne? Oradan geriye
   doğru inşa et.

## 5. Agent'lar için hızlı kontrol listesi

Her fikir kartı için şu dört soru sorulur (FİKİR KARTI'ndaki ek satırlara karşılık gelir):

- [ ] **Tek cümle testi:** "X için Y" veya tek cümlelik "vay" olarak söylenebiliyor mu?
- [ ] **5 saniye testi:** Jüri problemi 5 saniyede hissediyor mu? (somut kullanıcı, somut acı)
- [ ] **Demo anı:** Sunumda jüriye "tekrar göster" dedirtecek tek an tanımlı mı?
- [ ] **Kazanma yolu sayısı:** 5 yoldan kaçını taşıyor? (hedef: 2-3)
- [ ] **Ödül hedefi:** `01-brief.md`'deki ödül haritasından hangi 1-2 ödüle/kategoriye
      nişanlanıyor?
- [ ] **Kalabalık şerit uyarısı:** Fikir "bir AI agent / chatbot şunu yapar" ise, bükülmesi ne?
