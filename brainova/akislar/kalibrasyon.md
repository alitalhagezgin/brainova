# İsteğe bağlı geçmiş jüri karşılaştırması

Yalnız kullanıcı istediğinde çalıştır. Mevcut brief/rubriği otomatik yeniden üretme.
Analistten kaynaklı kör set ve ayrı cevap anahtarı iste. Üçten az proje veya karşılaştırılabilir
aynı edisyon/kategori yoksa yetersiz veri yazıp temel akışa dön. Web yoksa kaynaklı veri kullanıcıdan gelebilir.
Jüri simülatörünü KALİBRASYON MODU ile üç ayrı bağlamda, farklı çıktı dosyalarına çağır.
Anahtarı, brief'i ve kullanıcı yönelimini bu çağrılara aktarma. Alt agent yoksa gerçek körlük
sağlanamayacağını belirt; bu karşılaştırmayı kör test olarak adlandırma.

## Hesap


Amaç: jüri simülatörü + rubrik, geçmiş edisyonlarda gerçek jürinin verdiği sıralamayı ne kadar
yeniden üretiyor? Veri azdır, sonucu kesin hüküm değil **uyarı** olarak sun.

0. **Ortalama:** Her kartın her kriter puanını 3 çalıştırmanın ortalaması olarak al, ağırlıklı
   toplamı bu ortalamalardan hesapla. Aşağıdaki tüm ölçümler ortalama puanlarla yapılır. Ayrıca
   çift doğruluğunu her çalıştırma için ayrı hesapla ve **aralık** olarak raporla (örn.
   "ortalama %78, çalıştırmalar %67-83"). Çalıştırmalar arasında sonucu değiştiren çiftleri
   "kararsız çift" olarak işaretle.
1. **Derece sırası:** 1. > 2. > 3. > mansiyon/özel ödül > finalist > katılımcı.
2. **Çiftler:** Yalnızca **aynı grup** (edisyon + kategori) içindeki, sonucu farklı her kart
   çifti. Farklı edisyonları birbiriyle karşılaştırma.
3. **Çift doğruluğu** = (daha iyi dereceli kartın daha yüksek ağırlıklı toplam aldığı çift sayısı
   + eşitlikler × 0,5) / toplam çift. Kazanan (1-3) ile dereceye girmeyen (finalist/katılımcı)
   arasındaki çiftlerin doğruluğunu ayrıca raporla; bu çift yoksa "negatif örnek yok — sadece
   kazananların kendi arasındaki sıra test edildi" yaz.
4. **Sonuç:** toplam çift < 3 → ⚪ yetersiz veri. Aksi halde ✅ geçmiş setle uyumlu (≥ %75) · 🟡 şüpheli
   (%50-75) · ❌ güvenilmez (< %50). **Veri notu:** Çiftler aynı kartları paylaştığı için bağımsız gözlemler değildir. Kart/grup sayısını ve belirsizliği raporla; sırf çift sayısından yüksek güven ilan etme.
5. **Kriter teşhisi:** Her kriter için aynı çiftlerde, sadece o kriterin puanına göre doğruluk.
   Etiket: **ayrıştırıcı** (≥ %65), **nötr** (%50-65), **ters** (< %50), **ölçülemedi** (puanların
   çoğu "bilgi yok" ile 3).
6. **Ağırlık önerisi** — yalnızca sonuç 🟡/❌ ise veya en az bir kriter "ters" ise:
   - Sadece "Kaynak" sütununda **tahmini** yazan kriterlerin ağırlığı değişir. Şartnamede açıkça
     verilmiş ağırlıklara dokunma.
   - Ters kriterlerden 5-10 puan al, ayrıştırıcı kriterlere doğrulukları oranında dağıt.
     Kriter başına değişim en fazla ±10 puan, hiçbir kriter %5'in altına inmez, toplam %100.
   - Önerilen ağırlıklarla toplamları yeniden hesapla ve çift doğruluğunu yeniden ölç. Öneri en
     az bir çifti düzeltmiyorsa öneri yapma ("ağırlık değişikliği fayda sağlamadı" yaz).
   - Veri az olduğu için aşırı uyum riskini öneride açıkça belirt.
7. **Sapma notu (2-4 cümle):** Simülatör gerçek jüriden hangi yönde sapıyor? (örn. "özgünlüğü
   abartıp uygulanabilirliği küçümsüyor"; "gerçek jüri somut prototipi olan projeleri
   ödüllendirmiş"). Yanlış sıralanan çiftlerin gerekçelerinden çıkar. Bu not normal modda
   jüri simülatörüne verilir.
8. `01-kalibrasyon.md` başlıkları: **Sonuç** (simge, ortalama çift doğruluğu + çalıştırma aralığı ve kararsız çiftler, kazanan-kazanmayan
   doğruluğu, güven, çift/kart/grup sayısı) · **Çift tablosu** (`Grup | Daha iyi | Daha kötü |
   Toplamlar | Doğru mu`) · **Kriter teşhisi** · **Ağırlık önerisi** (veya "öneri yok") ·
   **Sapma notu** · **Karar** (kullanıcı onayından sonra doldurulur) · **Sınırlar** (bilgi
   düzeyi düşük kart sayısı, negatif örnek olup olmadığı).

## Yorum ve kullanıcı kararı

Aynı geçmiş sette ağırlık ayarlayıp başarı ölçmek bağımsız doğrulama değildir. Sonucu geçmiş
veriye uyum olarak adlandır. Öneri yalnız tahmini ağırlıklara uygulanır; resmi ağırlıkları değiştirme.
Kullanıcı kabul etmedikçe rubriğe yazma. Kabul edilmiş rubrik değişikliği yeni brief onayı gerektirir.
