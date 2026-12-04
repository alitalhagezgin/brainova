# Değerlendirme ve devam etme

Girdi: slug ve isteğe bağlı virgüllü rol listesi. Geçerli roller `brainova/katalog.json` içindeki
7 değerlendiricidir. Kullanıcının kendi `05-secim.md` kartı yeterlidir; havuz/puanlama zorunlu değildir.

1. `status <slug>` ve kullanıcı yönünü oku. Güncel brief onayı ve dolu kaynak kart gerekir.
   Kullanıcının kilitli kararlarını rol çağrılarına ekle.
2. Açık tur varsa onun rol listesi, girdi dosyası ve hash'i sabittir. Yardımcının durumuna göre:
   - `reviews_pending`: yalnız `pending_roles` listesini çalıştır.
   - `moderator_pending`: değerlendiricileri tekrarlamadan moderatöre geç.
   - `archive_pending`: sentez metadata'sını kontrol et ve turu kapat.
   - `input_changed` veya `context_changed`: yazmayı durdur; girdi/brief/rubrik değişikliğini göster. Kullanıcının tercihine göre
     eski içeriği geri yükle veya `cancel-round <slug> "gerekçe"` ile turu koruyarak iptal et.
   Açık turun kapsamını değiştirmek isteyen kullanıcıya mevcut turu tamamlama/iptal seçeneği sun.
3. Açık tur yoksa kullanıcının rol listesini kullan. Yoksa tam 7 rol veya odaklı birkaç rol
   önerebilirsin; kullanıcının kayıtlı seçimi varsa yeniden sorma. `start-round <slug>
   --roles cto,juri-uyesi` ile başlat. Rol listesi olmadan yardımcı 7 rol seçer. Sıfır rolden
   oluşan tur oluşturma; mevcut raporlarla sentez isteniyorsa yalnız güncel raporların rollerini
   kullan. Yeni turun girdi/hedef dosyasını kendin tekrar numaralandırma.
4. Eksik roller için ayrı bağlamlarda çağrı yap: tam girdi, yardımcıdan gelen SHA256, yönelim,
   brief/rubrik, gerekliyse ekip ve kendi çıktı yolu. Rol yalnız belirtilen kartı değerlendirir;
   dizindeki en yüksek sürümü kendiliğinden seçmez. Çıktı dilini çağrıya ekle. Her yeni rapor
   `brainova/language.md` içindeki sabit metadata ve çevrilebilir gövde biçimine uyar.
   Başarısız çağrıyı tamamlandı sayma. `status` güncel kalan işi hesaplar; `refresh` görünümü yeniler.
5. Seçili bütün raporlar aynı girdi/hash'e uyduğunda `moderator` çalışır. Tam girdi, hedef,
   tur numarası ve hash'i ver. Bu tur seçilmiş raporlar güncel; diğerleri eski veya yoktur.
   Eski bulgular hâlâ geçerliyse kullanılabilir, eski puanlar ortalamaya girmez.
6. Sentez önerilen değişiklikleri kullanıcı kararlarından ayırır. Metadata, tam kart ve kalan
   riskler doğrulandıktan sonra `close-round <slug>` çalıştır. Yardımcı girdi, sentez ve mevcut
   raporları değiştirilemez tur kopyalarına alır. Kesinti sonrası aynı komut güvenle tekrarlanabilir;
   arşiv çakışması varsa eski dosyayı değiştirme.
7. Rol/sürüm/karar/puan tablosunu, önemli çelişkileri ve moderatör önerisini göster. Yeni tur,
   değişikliklerin kabulü veya sunuma geçme kararını kullanıcıya bırak. Farklı rol kapsamlarının
   ortalamalarını doğrudan karşılaştırma; rol bazında değişim ve gerçek kanıt eksiğini göster.

Yeni bir sentez önceki sunumları eski kılar. Sentezde önerilen yön değişikliği kullanıcı tarafından
reddedilirse bunu günlüğe işle; sonraki karta kabul edilmiş gibi taşıma.
