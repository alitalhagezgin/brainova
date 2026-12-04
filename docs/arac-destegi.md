# Çalışma ortamları ve destek sözleşmesi

Brainova, kişinin veya ekibin kendi yarışma kaynağı ve kararlarıyla kullandığı terminal
tabanlı bir çalışma sistemidir. Hazır bağlantılar Claude Code ve Codex içindir;
Türkçe ve İngilizce kullanıcı çıktıları aynı ortak çekirdeği kullanır.

Ana kullanım Claude Code veya Codex terminal oturumudur. `python brainova.py` okunabilir
yerel yardımcıdır; `scripts/brainova.py` aynı işlemlerin JSON girişini korur. İkisi de
model yürütücüsü değildir. Kurulum, `doctor` ve günlük komutlar [terminal rehberindedir](terminal.md).

[Pixel Agents](pixel-agents.md), Claude Code için isteğe bağlı etkinlik görünümüdür.
Terminal ve yarışma kararlarının yerini almaz; Codex görselleştirmesi bu bağlantıda yoktur.
Kurulumu çekirdekten ayrıdır; normal kullanım ve ortam kontrolü bunu zorunlu tutmaz.

Brainova'nın rol ve akışları `brainova/` altında ortaktır. Bir araçta değişen model, başka
araçta aynı fikirleri veya puanları üretecek diye bir garanti yoktur. Uyum; kullanıcı
kararları, dosya biçimleri, sürüm ve devam etme davranışı üzerinden değerlendirilir.

| Özellik | Claude Code | Codex |
|---|---|---|
| Proje girişi | `CLAUDE.md` | `AGENTS.md` |
| Akış seçimi | `.claude/commands/` slash komutları | `.agents/skills/brainova/` veya doğal dil |
| Özel roller | `.claude/agents/*.md` | `.codex/agents/*.toml` |
| Ortak mantık | `brainova/` | `brainova/` |
| Durum yardımcısı | `brainova.py` okunabilir, `scripts/brainova.py` JSON | Aynı yardımcı |
| Kullanıcı dili | Türkçe / İngilizce | Türkçe / İngilizce |
| Pixel Agents görünümü | İsteğe bağlı, kayıtlı oturumları izler | Bu bağlantıda desteklenmez |
| Web, alt agent ve paralellik | İstemci/hesap/izinlere bağlı | İstemci/hesap/izinlere bağlı |

Girişler repoda hazırdır; son kullanıcı bunları üretmek zorunda değildir. Güncel istemci
kullanılması önerilir. Özel agent seçimi yoksa ortak rol dosyası genel alt agent'a verilebilir.
Hiç alt agent yoksa aynı roller sırayla çalıştırılabilir; bağımsız bağlam güvencesi azalır.
Web yoksa belgeler üzerinden çalışılır; araştırma ve doğrulama yapılmış sayılmaz.
Dosya erişimi yoksa yerel çalışma hattı kullanılamaz; yalnız sohbet arayüzüne tam destek iddia etmiyoruz.

Windows PowerShell'de yardımcı komutlar `.\scripts\run-python.ps1 brainova.py ...`
ile çalıştırılabilir. Başlatıcı kurulu Python 3.11+ ortamını bulur; kendi başına
Python kurmaz. Pixel Agents'ın Node.js gereksinimi ortak çekirdeğe taşınmaz.

## Doğrulama düzeyleri

Her iki bağlantı için yapılandırma, ortak kaynağa yönlendirme ve geçici klasörde durum
senaryoları otomatik denetlenir. Bu kontroller model çıktısının kalitesini veya istemci
arayüzündeki keşfi kanıtlamaz. Gerçek hesapla canlı oturum kontrolü
[uyumluluk listesi](uyumluluk-kontrolu.md) üzerinden ayrıca kaydedilir.

## Başka araç ekleme

1. Ortak kuralları yükleyen küçük bir proje giriş dosyası oluştur.
2. Kullanıcı isteklerini mevcut `brainova/akislar/` dosyalarına yönlendir. Yeni iş akışı
   mantığını bağlantıya kopyalama; gerekiyorsa ortak çekirdekte geliştir.
3. Rol adlarını `brainova/katalog.json` ile eşleştir. Araca özgü araç adları ve model
   ayarları bağlantıda kalır; ortak roller bir sağlayıcı API'sine bağlanmaz.
4. Dosya okuma/yazma, SHA256, kullanıcıya soru sorma, web ve alt agent yeteneklerini kontrol et.
   Eksik yetenek ve sıralı çalışma sınırlarını belgede belirt. İzinleri kendiliğinden genişletme.
5. Aynı kurgu örneği ve devam etme senaryolarını doğrula; test edilmemiş desteği test edildi diye etiketleme.

Bu yapı tek çalışmada farklı sağlayıcı API'lerini birlikte yöneten bir sunucu içermez.
API yürütücüsü veya başka araç bağlantısı ayrı bir katkı olarak eklenebilir.

Kaynaklar: [Codex proje talimatları](https://learn.chatgpt.com/docs/agent-configuration/agents-md),
[Codex skills](https://learn.chatgpt.com/docs/build-skills),
[Codex alt agent tanımları](https://learn.chatgpt.com/docs/agent-configuration/subagents),
[Claude Code subagents](https://code.claude.com/docs/en/sub-agents),
[Claude Code komutları](https://code.claude.com/docs/en/slash-commands).
