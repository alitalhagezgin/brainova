# Türkçe ve İngilizce kullanım

[English](en/languages.md)

Brainova Türkçe (`tr`) ve İngilizce (`en`) çalışma dillerini paket olarak destekler.
Yeni bir İngilizce istek İngilizce, Türkçe istek Türkçe bir yarışma başlatır; açık dil
tercihin konuşmanın dilinden önceliklidir. Mevcut yarışmanın kayıtlı dili kendiliğinden değişmez.

```bash
python scripts/brainova.py init kampus-demo --language en
python scripts/brainova.py language kampus-demo tr
python scripts/brainova.py status kampus-demo
```

İlk komut yalnız yeni çalışma alanını oluşturur; model çağırmaz. Alan zaten varsa tekrar
başlatmak yerine ikinci komutla dil seçilir. `en-US` gibi bölgesel etiketler mevcut `en`
paketine eşlenir; ayrı Amerikan/İngiliz İngilizcesi yerelleştirmesi iddia edilmez.

## Neler değişir

Başlangıç şablonları, durum görünümü, sonraki adım/hata mesajları ve bundan sonra üretilecek
metinlerin dili değişir. Brief, fikir kartı, rapor ve sunum başlıkları seçilen dilde yazılır.
Geçmiş karar metinleri ve eski çıktılar otomatik çevrilmez. Dil değişimi tek başına yeni tur
açmaz, raporları geçersiz kılmaz veya brief onayını değiştirmez.

Eski bir brief'i gerçekten çevirmeyi istersen metin değişeceği için normal içerik özeti ve
onay kuralları uygulanır. Sistem bunu yalnız arayüz dili değişmiş gibi ele almaz.

## Neler sabit kalır

Dosya adları, klasörler, rol/fikir ID'leri, JSON anahtarları ve teknik durum kodları sabittir.
Yeni raporlarda makine alanları `Input`, `Input SHA256`, `Round`, `Date`, `Verdict`, `Score`
olarak yazılır. `Verdict` değerleri `strong`, `conditional`, `weak`; rapor gövdesi Türkçe veya
İngilizce olabilir. Eski Türkçe alanlar ve `Karar/Puan` bölümleri hâlâ okunur; kullanıcı
dosyalarını dönüştürmek gerekmez. Çelişen çift dilli metadata güncel rapor kabul edilmez.

## Araç girişleri

| Türkçe Claude komutu | İngilizce adı |
|---|---|
| `/yarisma-baslat` | `/start-competition` |
| `/ekip` | `/team` |
| `/fikir-uret` | `/generate-ideas` |
| `/fikir-ele` | `/compare-ideas` |
| `/fikir-degerlendir` | `/review-idea` |
| `/sunum-hazirla` | `/prepare-presentation` |
| `/durum` | `/status` |
| `/hafiza` | `/memory` |

Bunlar aynı akışın farklı giriş adlarıdır. İngilizce komut kullanmak mevcut Türkçe yarışmanın
dilini kendiliğinden değiştirmez. Codex'te `$brainova` sonrasındaki isteğini iki dilde de yazabilirsin.

Ortak rol/akış kaynakları şu anda Türkçe tutulur; modelin çıktısının Türkçe olması zorunlu
değildir. Katkı için [İngilizce dil paketi rehberi](en/languages.md), teknik sözleşme için
[ortak dil politikası](../brainova/language.md) kullanılabilir. İngilizce örnek
[Campus Sharing](../ornekler/campus-sharing-en/README.md) altında yer alır.
