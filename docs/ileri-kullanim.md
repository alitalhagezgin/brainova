# İleri kullanım

## Rol, kapsam ve dil

Kullanıcının seçtiği üretici/değerlendirici listesi `00-yonelim.md` içinde tutulur. Rol adları
`brainova/katalog.json` içindedir. Tam üretim 5 rol ve hibrit turla genişletilebilir;
tam değerlendirme 7 roldür. Her rol çalıştırıldığında model/araç kullanımı maliyet doğurabilir;
Brainova abonelik veya API kullanımını ücretsiz hale getirmez.

Türkçe varsayılandır. Başka dil isteyebilirsin; makine metadata anahtarları ve dosya adları
sabit kalır. Yerel özelleştirme için yönelim dosyasını kullan. Herkese yararlı rol/akış
geliştirmeleri ortak çekirdeğe katkı olarak sunulabilir.

## Jüri kalibrasyonu

Özellikle istersen geçmiş projelerin kaynaklı kör karşılaştırması yapılabilir. Geçmiş edisyon
verisi bulunması zorunlu değildir; yetersiz veride bu katman atlanır. Aynı geçmiş sette ağırlık
ayarlamak bağımsız başarı doğrulaması sağlamaz. Ayrıntı: `brainova/akislar/kalibrasyon.md`.

## Graphify

Bilgi grafiği temel kurulumun parçası değildir. İsteğe bağlı üçüncü taraf araçtır; kendi
kurulum ve hesap gereksinimleri geçerlidir. Daha önce desteklenen kurulum komutları:

```bash
uv tool install graphifyy
graphify install
```

Windows'ta kurulu sürüm gerektiriyorsa `graphify install --platform windows` kullanılır.
Güncel araç yönergelerini kontrol et; otomatik kurulum yapılmaz. Kurulu graphify skill'i/CLI'si
seçtiğin ortamda mevcut olmalıdır. Bu sürüm graphify için iki araç arasında canlı uyumluluk
garantisi vermez. Eski `.claude/graf/birlestir.py` otomatik çağrılmaz; yeni kaynak yolları
ve kenar türlerinin korunması için ayrıca uyarlanması gerekir.

Grafik oluştururken hangi yarışmaların işleneceğini seç; token maliyeti ve özel ekip içeriği
olabileceğini hesaba kat. Grafik türetilmiştir; durum ve onay için kullanılmaz.

## Terminal yardımcıları

Python 3.11+ ve standart kütüphane yeterlidir. Windows'ta `python` yerine `py -3` gerekebilir.
Komutları repo kökünde çalıştır:

```bash
python scripts/brainova.py init kendi-yarismam
python scripts/brainova.py route kendi-yarismam fikrim-var
python scripts/brainova.py status kendi-yarismam
```

Onay verilmiş brief/rubrik için `approve-brief`; kullanıcının seçtiği değerlendirme için
`start-round <slug> --roles cto,hedef-kullanici`; tamamlanan sentez için `close-round` kullanılır.
Bu komutlar model çağırmaz ve kullanıcı adına karar vermez. Yetkilendirilmiş kararları kaydeder.
Bir yarışmaya aynı anda bir yazıcı kullan. Aktif girdi değiştiğinde kullanıcı kararıyla
`cancel-round <slug> "gerekçe"` yapılabilir; eldeki raporlar korunur.

JSON kaydı olmayan eski yarışmalar otomatik dönüştürülmez. Mevcut dosyalar okunabilir;
geçmiş onaylar, sürüm hash'leri ve karar tarihleri tahminle üretilmemelidir.
