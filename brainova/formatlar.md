# Ortak çıktı biçimleri

## Yarışma dosyaları

`00-kaynak/` belgeler/link notları; `00-yonelim.md` kullanıcı yönü; `00-ekip.md` kişi/ekip;
`01-brief.md` kaynaklı özet; `01-rubrik.md` kriter/ağırlık; `02-fikirler/` seçilen üreticiler;
`03-havuz.md` adaylar; `04-puanlama.md` karşılaştırma; `05-secim.md` kullanıcının mevcut kartı;
`06-degerlendirme/` rol raporları; `07-sentez-vN.md` önerilen yeni sürüm;
`08-sunum/` sunum planı ve soru-cevap. Dosyaları içerik üretilince oluştur.

## Fikir kartı

```markdown
### F-AU-01: Başlık
- **Problem:** Kim, hangi acı; kaynak veya varsayım.
- **Çözüm:** Somut yaklaşım.
- **Hedef kullanıcı:** Segment.
- **Fark / neden şimdi:** Gerekçe; benzerlerine göre fark.
- **Rubrik uyumu:** İlgili kriterler.
- **Yarışma süresinde MVP:** Gösterilecek gerçek/mock kapsam.
- **Tek cümle:** Anlaşılır açıklama.
- **Demo anı:** Gösterilecek kanıt; demo gerekmiyorsa gerekçesi.
- **Kazanma yolu:** Ödül/örüntü veya kullanıcının başarı hedefi.
- **Ekip avantajı:** Bilinen avantaj veya bilinmiyor.
- **En büyük risk:** Tek somut risk.
```

Önekler PA, TK, AU, İM, JK; hibrit `F-AU-H01`, havuz `H-01`, kullanıcının kendi fikri `U-01`.
Birleşen kartlarda `Kaynak ID'ler`, hibritte `Kaynak fikirler` korunur. Kaynak ID'ler silinmez.
`05-secim.md` tam kartı, seçim tarihi, kullanıcı notları ve seçimin kaynağını taşır.

## Rubrik ve puanlama

`Kriter | Ağırlık % | Kaynak | 1 puan | 5 puan`; ağırlıklar toplamı 100.
Resmi kriter/ağırlık ile tahmini olanı ayır. Puanlar 1–5, toplam her yerde
`Σ(puan / 5 × ağırlık)` ile 0–100'dür. Zorunlu puan dağılımı yoktur.
Eşit toplamda ek kontroller açıklanır; referans örüntüler ana toplamı değiştirmez.

## Rol raporu

Yeni raporlar için aşağıdaki altı makine alanı sabittir; değerlerde backtick kullanılmaz.
Gövde, başlıklar ve gerekçeler yarışmanın diline çevrilir. Ayrıntı `brainova/language.md` içindedir:

```markdown
**Input:** 05-secim.md
**Input SHA256:** 64 haneli küçük harfli SHA256
**Round:** açık tur numarası
**Date:** YYYY-MM-DD
**Verdict:** conditional
**Score:** 7/10

## Karar
Güçlü / Şartlı / Zayıf
## En güçlü 3 yön
## En kritik 3 sorun
## Somut iyileştirme önerileri
## Cevaplanması gereken sorular
## Puan
7/10 — bu rolün merceğinden gerekçe.
```

Verdict değerleri yalnız `strong`, `conditional`, `weak`; puan 0–10 aralığıdır.
Mevcut `Değerlendirilen sürüm / Girdi SHA256 / Tur / Tarih` alanları ve `Karar / Puan`
bölümleri de okunur; eski dosyalar bu değişiklik için yeniden yazılmaz.
Girdi hash'ini yardımcı aracın `start-round`/`status` çıktısından al; tahmin etme.
İskeleti tamamlanmış rapor olarak bırakma. Sadece bu tur seçilmiş roller zorunludur.
Eski rapor soruları kullanılabilir; eski puan güncel ortalamaya girmez.

## Sentez

Yeni ilk satırlar `**Round:** <sayı>`, `**Input:** <tam dosya adı>`, `**Input SHA256:** <hash>`,
`**Date:** YYYY-MM-DD`. Eski Türkçe alanlar da okunur. Çıktı `start-round` tarafından verilen hedef dosyadır.
İçerik: ortak görüş/çelişki, önerilen tam kart, `Değişiklik | Neden | Kaynak rol | Kullanıcı
kararı (önerildi/kabul/reddedildi)`, kalan riskler, referans kontrolü, demo planı,
bir dakikalık pitch (yaklaşık 120–140 kelime), sonraki adım önerisi.
Fikir sürümü için ayrıca v2/v3 sayacı kullanma; dosya sürümü vN tek sürümdür.

## Sunum

Yeni ilk satırlar `**Source card:** <05-secim.md veya 07-sentez-vN.md>`,
`**Input SHA256:** <hash>`, `**Date:** YYYY-MM-DD`. Eski Türkçe alanlar da okunur.
İki çıktı da aynı karta dayanır. Fikrin kendisini değiştirme. Verilmeyen süreyi
varsayım olarak etiketle, konuşma süresini kelime sayısıyla kontrol et.

## Durum kaydı (schema_version: 1)

`durum.json`: slug, language (`tr`/`en`; eksikse `tr`), route (`kesif`/`fikrim-var`/`sunum`/null), brief_approval (hash/null),
active_round (null veya id/input/input_sha256/brief_sha256/output/roles/started_at), rounds (aynı
alanlarla birlikte output_sha256/archive/closed_at), decisions (at/text). Tarihler ISO 8601'dir;
hesaplanan durumlar dosyalardan okunur. Rapor, aynı tur numarası ve geçerli karar/puan taşımalıdır.
`durum.md` bu kayıttan üretilir. Kullanıcı açıklamaları `00-yonelim.md` içinde tutulur.
Dosya özeti içerik değişikliğini saptar; hukuki doğrulama veya gerçek kullanıcı onayı kanıtı değildir.
