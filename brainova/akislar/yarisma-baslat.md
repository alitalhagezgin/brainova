# Yarışmaya başla veya başlangıca devam et

Slug verilmediyse yarışma adını sor ve kısa bir slug öner. Yarışma zaten varsa önce
`durum` akışını uygula; başlangıç adımlarını veya araştırmayı otomatik tekrarlama.

1. İlk mesajda en fazla üç konu sor: şartname/PDF/link/metin, kullanıcının hedefi ve kalan
   süre, başlangıç yolu (fikrim yok / fikrim var / sunuma hazırlanıyorum). Kullanıcının
   zaten verdiği cevapları tekrar isteme. Tek kişi veya ekip bilgisini kısa bir ek soruyla al.
2. `brainova/language.md` üzerinden çıktı dilini belirle; `python scripts/brainova.py init
   <slug> --language tr` veya `--language en` ile boş çalışma oluştur. Python yoksa yalnız
   `00-yonelim.md` ve `00-ekip.md` şablonlarını kopyala, kaynak ve çıktı klasörlerini oluştur;
   durum kaydını çıktı dilini de kaydederek `brainova/formatlar.md` sözleşmesiyle başlat.
   İngilizce şablonlar `brainova/sablonlar/en/` altındadır. Gelecek çıktılar için boş
   brief/seçim/sentez dosyaları oluşturma. Var olan klasörün üzerine başlangıç yapma.
3. Kullanıcı yönünü `00-yonelim.md` içine kaydet: hedef, yol, süre, bilinen kısıtlar, dil,
   araştırma erişimi, seçilmiş roller. `route <slug> <kesif|fikrim-var|sunum>` ile yolu kaydet.
   İlk kullanımda kalibrasyon ve graphify kapalıdır. Web/alt agent erişimini gerçekte denetle;
   modelden çıkarım yapma. Harici kurulum ya da ücretli araç satın alma gerektirme.
4. Kaynakları `00-kaynak/` içine koy: dosya, kaynak URL'sini taşıyan Markdown notu veya
   kullanıcının yapıştırdığı metin. Yalnız yönlendirme dosyası, boş yorum veya `.gitkeep`
   kaynak sayılmaz. Okunabilir kaynak yoksa bunu iste ve bekle. Yarışma henüz duyurulmamışsa
   kullanıcı kendi brief'ini kaynak olarak verebilir; resmi şartname gibi etiketleme.
5. `yarisma-analisti` rolünü yalnız gerçek kaynaklarla çalıştır. Çıktı `01-brief.md` ve
   `01-rubrik.md`; brief içinde kullanıcı hedefi, teslim takvimi, kaynaklar, resmi kısıtlar,
   benzerlik uyarıları ve açık sorular bulunur. Web erişimi yoksa bu iki dosya verilen
   belgelerden hazırlanır. Belirsiz bilgiler doğrulanmış sayılmaz.
6. Kullanıcıya brief özeti, resmi/tahmini kriterler ve ağırlıklar, açık sorular ve önerilen
   çalışma kapsamını göster. Başlangıç önerisi: 3 üretici × 3 fikir, hibrit kapalı;
   kullanıcı tam üretim veya farklı roller seçebilir. Kullanıcının brief, tahmini ağırlıklar
   ve yön tercihini al. Cevap bekleniyorsa dur; onay zaten verildiyse tekrar isteme.
   Kabulden sonra `approve-brief <slug>` ve gerekirse `decide <slug> "karar"` çalıştır.
   Brief/rubrik değişmişse önceki onayın geçersiz olduğunu bildir, güncel içerik için onay al.
7. Ekip için başlangıçta kişi sayısı, güçlü alanlar ve ayırabilecek zaman yeterlidir.
   Kullanıcı ayrıntı isterse `ekip` akışına geç; uzun mülakatı zorunlu tutma. Bilinmeyeni
   bilinmiyor bırak. Ekip bilgisi vermeden devam etme tercihini kaydet.
8. Yola göre devam:
   - `kesif`: kullanıcının seçtiği kapsamla `fikir-uret` öner.
   - `fikrim-var`: kullanıcının fikrini ortak karta dönüştür, değiştirilen anlam varsa göster,
     kabul edilen kartı `05-secim.md` içine yaz; üretim/eleme atlandı kararını kaydet.
     Değerlendirme rollerini kullanıcıyla belirle.
   - `sunum`: mevcut fikri aynı biçimde `05-secim.md` içine kaydet, teslim/sunum süresini
     tamamla. Kullanıcı değerlendirmeyi atlayıp doğrudan sunuma geçebilir; eksik kanıtı göster.

Her kapanışta dosya yollarını ve tek bir net sonraki adımı göster. Kalibrasyon ancak kullanıcı
özellikle isterse `brainova/akislar/kalibrasyon.md` üzerinden çalışır.
