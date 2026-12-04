---
description: graphify ile Brainova'nın proje bilgi grafiğini günceller (guncelle) veya grafiğe projeler arası bir soru sorar.
argument-hint: guncelle | "soru"
---

Argüman: `$ARGUMENTS`

Bu komut Brainova'nın **türetilmiş hafıza katmanını** (graphify bilgi grafiği) yönetir. Kesin
durum bilgisi için bu grafiği değil `durum.md`'yi kullan (bkz. CLAUDE.md → Hafıza katmanları).

## A) `guncelle` (veya argüman boşsa)

1. Proje kökünde `graphify-out/graph.json` var mı bak.
2. `graphify` skill'ini proje kökü (`.`) üzerinde çalıştır:
   - Grafik **yoksa**: tam çalıştırma, `--no-viz` OLMADAN (HTML görselleştirme de üretilsin).
   - Grafik **varsa**: `--update` ile artımlı çalıştırma (sadece değişen dosyalar).
   Skill'in kendi adımlarını eksiksiz izle (kurulum kontrolü, dosya tespiti, maliyet raporu).
   **Birleştirme kuralı (atlanmaz):** graphify bitince proje kökünden
   `<graphify-out/.graphify_python içindeki yorumlayıcı> .claude/graf/birlestir.py` çalıştır.
   Aynı ajanı/komutu README ve CLAUDE.md'den gelen kopyalarla tek düğüme toplar, `takma-adlar.json`'daki
   elle çiftleri birleştirir, toplulukları 2.0 çözünürlükle yeniden hesaplar ve raporu/HTML'i
   yeniden üretir. Çıktıda `Yeni: …` adlı bir topluluk varsa ona anlamlı bir ad bul ve
   `.claude/graf/topluluk-adlari.json` → `topluluk_adlari`'na ekleyip (dosya yoksa oluştur; git'e girmez) betiği `--yeniden-kumele` ile
   tekrar çalıştır. Önce `--kuru` ile neyin birleşeceğine bakmak serbesttir.
3. Bittiğinde kullanıcıya göster:
   - Kaç dosya işlendi / değişti, düğüm ve kenar sayısı, token maliyeti.
   - `graphify-out/GRAPH_REPORT.md`'deki en önemli 3-5 topluluk (community) ve "beklenmedik
     bağlantılar".
   - Grafik dosyalarının yolları (`graphify-out/graph.html`, `GRAPH_REPORT.md`).
4. Her yarışmanın `durum.md`'sine dokunma. Sadece proje kökündeki `graphify-out/` değişir.

## B) Soru (tırnak içinde metin)

1. `graphify-out/graph.json` yoksa: "Henüz bilgi grafiği yok, önce `/hafiza guncelle`
   çalıştır." de ve dur.
2. `graphify` skill'inin **query** modunu soruyla çalıştır (`/graphify query "<soru>"`).
   Soru belirli iki kavram arasındaki bağı soruyorsa `path`, tek bir kavramı açıklatıyorsa
   `explain` modunu kullan.
3. Cevabı verirken:
   - Her iddianın hangi dosyadan geldiğini (düğümün kaynak dosyası) belirt.
   - INFERRED / AMBIGUOUS kenarlara dayanan çıkarımları açıkça "çıkarım" diye işaretle.
   - Soru bir yarışmanın **güncel durumu** hakkındaysa (hangi tur, kim eksik vb.) grafiği değil
     `durum.md`'yi oku ve kullanıcıya `/durum <slug>`'ı öner.

## Ne zaman güncellenmeli?

- Bir yarışmada aşama 2, 3 veya 4 tamamlandığında (yeni havuz, sentez veya sunum planı).
- `referans/` altına yeni bir dosya eklendiğinde.
- Yeni bir yarışmaya başlamadan önce (geçmiş yarışmaların dersleri sorgulanabilsin diye).
