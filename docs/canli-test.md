# Canlı istemci denemeleri

Bu denemeler gerçek Claude Code/Codex model oturumları açar ve hesabın kullanım hakkını tüketir.
Otomatik test veya CI değildir. İlgili CLI kurulu ve oturum açılmış olmalıdır.
Model, izin ve Windows sandbox ayarları mevcut istemci yapılandırmasından gelir;
runner hesap değiştirmez, kalıcı güven kaydı yazmaz ve sandbox'ı devre dışı bırakmaz.
Codex denemeleri normal oturum kaydı kullanır; CLI geçmişinde kurgu test oturumları görünebilir.
`--ephemeral` bazı istemci sürümlerinde alt agent'ın ana konuşma bağlamını yüklemesini
engelleyebildiği için bu denemede kullanılmaz.

## Hazırlık

Python 3.11+ ile repo kökünde, reponun dışında boş bir geçici konum seç:

```bash
python scripts/live_smoke.py prepare --directory /tmp/brainova-live
```

Windows'ta örneğin `%TEMP%` altındaki yeni bir klasörün tam yolunu kullan.
Hazırlık, yalnız Git'te paylaşılabilen dosyalardan iki bağımsız kopya oluşturur.
Kişisel yarışmalar, grafik ve yerel hesap dosyaları kopyalanmaz. Kaynak kurgu örnektir.
Dosyalar mevcutsa hazırlık üzerine yazmaz; klasörü kendiliğinden silmez.

## Adımlar

Her çağrıda `--engine codex` veya `--engine claude` seçilir. Örnek:

```bash
python scripts/live_smoke.py run --directory /tmp/brainova-live --engine codex --step blank
```

| Adım | Girdi ve kontrol |
|---|---|
| `blank` | Kaynaksız gerçek başlangıç; kayıt oluşturulmalı, brief/sentez üretilmemeli. |
| `idea-brief` | Kurgu kaynak ve kullanıcının fikri; gerçek brief/rubrik oluşturulup onay beklenmeli. |
| `review-first` | Test kullanıcısının onayı ve iki rol; yalnız CTO raporu tamamlanmalı. |
| `review-rest` | Yeni oturumda yalnız eksik hedef kullanıcı; CTO dosyası değişmemeli. |
| `moderator` | Yeni oturumda yalnız sentez; iki değerlendirme dosyası değişmemeli. |
| `archive` | Yeni oturumda yalnız arşiv kapanışı; roller tekrarlanmamalı. |
| `discovery` | Önceden onaylı kurgu brief hazır girdi; yalnız iki üreticiden birer yeni fikir. |
| `select-lower` | Hazır kurgu havuz/puanlar; kullanıcının düşük puanlı H-02 seçimi kaydedilmeli. |
| `presentation` | Onaylı brief ve mevcut kart hazır girdi; değerlendirme zorunlu olmadan sunum. |

İlk altı adımı tabloda verilen sırayla çalıştır. Son üçü ayrı yarışma klasörlerindedir;
birbirinden bağımsızdır. Hazır girdiler runner tarafından kurulur; modelin o girdileri
ürettiği veya bütün başlangıç yollarının sıfırdan sınandığı iddia edilmez.
Her rolun ayrı alt agent'ta mı, sıralı mı yürüdüğünü transkriptten ayrıca kontrol et.

Modelin son yanıtı başarılı görünse bile beklenen dosya/durum yoksa deneme geçmez.
İstemci hatası, süre sınırı ve hesap kotası ürün hatasından ayrı kaydedilir.
Claude çağrıları için çağrı başına 2 USD üst sınır ayarlanır; bu başarılı tamamlanma
garantisi veya her model/hesap için maliyet tahmini değildir. Varsayılan süre sınırı 240 saniyedir.

## Sonuçlar ve sınırlar

Özetler `results-<engine>-<step>.json`, ham oturumlar `logs/<engine>/` altında kalır.
Ham kayıtlarda yerel yollar veya istemci bilgisi olabilir; doğrudan açık repoya ekleme.
Paylaşılabilir sonuç kaydında araç/sürüm, işletim sistemi, denenen adım, geçen/kalan,
hesap/izin engeli ve elle incelenen davranış yeterlidir.

Bir senaryo başarısızsa önce transkripti ve dosyaları incele. Yeniden deneme için yeni,
boş bir çalışma kopyası tercih et; başarısızlığı otomatik tekrarlarla gizleme.
Sunumda süre sınırı sonrası yalnız eksik çıktıyı tamamlamak için aynı kopyada
`--step presentation --resume --timeout 480` kullanılabilir. Geçerli mevcut sunumun
hash'i kontrol edilir; eski ham kayıtlar `attempt-*` kopyalarıyla korunur.
Bu denemeler tek bir işletim sistemi/hesap/modeldeki gözlemdir; kalite veya tüm sürümler
için uyumluluk garantisi değildir. [Uyumluluk kaydı](uyumluluk-kontrolu.md).
