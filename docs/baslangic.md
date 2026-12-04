# İlk yarışman

Önce [README](../README.md) içinden çalışma ortamını aç. Aynı anda yalnız bir aracın aynı
yarışmaya yazmasını öneriyoruz; farklı yarışmalar ayrı klasörlerde bağımsızdır.

İngilizce kullanım için [English quickstart](en/getting-started.md), dil değiştirmek için
[dil rehberi](diller.md) bulunur. İngilizce komut adları aynı ortak iş akışlarına yönlenir.

Terminalde `python brainova.py doctor` ile yerel kurulumunu kontrol et; sonra `claude`
veya `codex` aç. Aşağıdaki istekler AI aracının konuşmasına yazılır. Python yardımcısı
model çağırmaz ve kurulum kontrolü hesabın kullanım hakkını doğrulamaz.

Windows PowerShell'de ortam kontrolü için `.\scripts\run-python.ps1 brainova.py doctor`
kullanabilirsin. Bu rehberdeki diğer `python` komutlarında da aynı başlatıcı kullanılabilir;
kurulum ayrıntıları [terminal rehberindedir](terminal.md).

## Başlangıç noktanı söyle

| Durumun | Claude Code | Codex |
|---|---|---|
| Fikrim yok | `/yarisma-baslat kampus-2030` | `$brainova kampus-2030 yarışmasına başlayalım; fikrim yok.` |
| Fikrim var | Aynı komut, ardından fikrini yaz | `$brainova fikrim-var yoluyla kampus-2030 yarışmasını başlat.` |
| Sunuma hazırlanıyorum | Aynı komut, ardından sunum istediğini söyle | `$brainova kampus-2030 için mevcut fikrimle sunuma hazırlanmak istiyorum.` |

Başlangıçta yarışma kaynağı, hedefin, kalan zaman ve kişi/ekip bilgisi yeterlidir.
Şartnameyi PDF/metin olarak `yarismalar/kampus-2030/00-kaynak/` içine koyabilir,
link verebilir veya metni konuşmaya yapıştırabilirsin. Link okunamıyorsa metni paylaş.
Şartname yoksa kendi yarışma brief'inle çalışabilirsin; bu durumda resmi koşullar doğrulanmış sayılmaz.

Brainova brief ve değerlendirme kriterlerini çıkarır. Resmi/tahmini ayrımını kontrol et,
ağırlıkları ve hedefini düzelt, sonra onayla. Bu onaydan sonra seçtiğin yola geçilir.
Kalibrasyon veya bilgi grafiği kurman gerekmez.

## Kendi kararların

- "Fikir üretimini 3 rolle ve 3'er fikirle sınırlayalım."
- "Bu fikir benzerlerine yakın ama benim için öğrenme değeri yüksek; koruyalım."
- "H-01 daha yüksek puanlı olsa da H-02'yi seçiyorum."
- "Sadece CTO ve hedef kullanıcı görüşünü istiyorum."
- "Bu öneriyi reddediyorum; fiziksel donanım eklemeyelim."
- "Yeni değerlendirme yapmadan bu kartla sunum planına geçelim."

Bu tercihler yarışmanın yönelim dosyasına ve karar günlüğüne kaydedilir. Resmi yarışma şartlarıyla
çelişki varsa sistem bunu açıklar. Puan veya örüntü kullanıcının seçimini otomatik değiştirmez.

## Kaldığın yerden devam

Claude Code: `/durum kampus-2030`. Codex: `$brainova kampus-2030 için nerede kaldım?`
Aktif tur varsa eksik roller, yalnız moderatör veya arşiv işi gösterilir. Kapatıp açınca
aynı işi yeniden başlatmak gerekmez. Yeni turu veya kapsam değişikliğini sen seçersin.

İstersen salt okunur durumu terminalden de görebilirsin:

```bash
python brainova.py list
python brainova.py status kampus-2030
```

Makine çıktısı için `--json` ekle. İnsan tarafından okunabilir özet seçili raporların
kaçının hazır olduğunu, eksik rolleri ve sonraki adımı gösterir; durum sormak rol çalıştırmaz.
Komut ayrıntıları: [terminal rehberi](terminal.md).

`durum.json` işlem kaydıdır; `durum.md` okunabilir görünüm. Eski görünümü yenilemek için
`python scripts/brainova.py refresh kampus-2030` kullanılır. Onay sadece dolu dosyadan çıkarılmaz.
Brief/rubrik değişirse onay, kart değişirse bağlı değerlendirmeler/sunumlar eski sayılır.

## Dosyaların

Kaynaklar `00-kaynak/`, hedef/kararlar `00-yonelim.md`, kapasite `00-ekip.md`,
seçtiğin tam kart `05-secim.md`, rol raporları `06-degerlendirme/`, önerilen sürümler
`07-sentez-vN.md`, sunum planı ve soru-cevap `08-sunum/` altında bulunur.
Henüz üretilmemiş aşamalar için çıktı dosyası bulunmaması normaldir.

Çalışmalar Git dışında kalır. Repo güncellemesi bunları yedeklemez; ayrı bir klasöre veya
tercih ettiğin özel depoya yedekleyebilirsin. Ayrıntı: [veri ve paylaşım](veri-ve-paylasim.md).

Claude'un gerçekten ayrı alt agent olarak çalıştırdığı işleri görmek istersen
[isteğe bağlı Pixel Agents görünümünü](pixel-agents.md) açabilirsin. Kurulum ve yarışma
akışı için zorunlu değildir; Codex etkinliğini bu bağlantıda göstermez.
