# Ofis Ekibi

Ofis Ekibi, Codex’te tek sohbetten kreatif üretim ve revizyon yönetmeye yarayan bir skill. Ana ajan brief’i okur, iş için gereken uzmanları seçer ve bir ajanın ürettiği dosyayı sonraki ajana devreder. Projenin Codex sohbetinde ilk görevi `$ofis-ekibi` ile ver. Ekip gereken rolleri arka planda seçer. Revize için aynı sohbete yalnızca değiştirmek istediğin şeyi yaz.

## Mac’te kurulum

[Mac kurulum ZIP’ini indir](https://github.com/emreetosunn/ofis-ekibi/releases/latest/download/Ofis-Ekibi-Mac.zip), arşivi aç ve `Ofis-Ekibini-Kur.command` dosyasına çift tıkla. Kurucu gerekli bağımlılıkları yükler, React ve Remotion ile kısa bir MP4 üretir ve ilk ve son karedeki hareketi kontrol eder. Ardından Codex’i yeniden açıp bir sohbette `$ofis-ekibi` yaz.

İlk kurulum internet bağlantısı gerektirir. Apple Silicon üzerinde denenmiştir. Yerel render testi için API anahtarı gerekmez. İsteğe bağlı bulut üretimi ve seslendirme, seçtiğin servise erişim gerektirebilir. [Kurulum ayrıntıları](ofis-ekibi/KURULUM.md)

## Örnek kullanım

> $ofis-ekibi Bu klasördeki ürün fotoğrafı, logo ve onaylı metinden 8 saniyelik dikey bir ürün tanıtımı hazırla. Logoyla kapat. MP4’ü ve düzenlenebilir sahneyi teslim et.

Stratejist (bu rolü lider üstlendiyse ekip lideri) işe seçili müşteri klasöründeki `.agents/product-marketing.md` ile başlar. Dosya eksikse onaylı kaynaklardan bir taslak çıkarır. Marka bilgisi sonraki sohbetlerde aynı projeden okunur. Tek kampanyaya ait fikirler işin brief’inde kalır. Reklam metnini hazırlayan senarist `ad-creative` kullanarak marka dosyasını sahnelere ve ekran metnine dönüştürür. [Pazarlama modüllerinin kaynağı](https://github.com/coreyhaines31/marketingskills)

İlk teslimden sonra aynı sohbette revize verebilirsin.

> Son karede logoyu biraz büyüt. Süreyi, metni ve önceki hareketleri koru. Yeni sürümü ayrı kaydet.

Ekip, ilk örnekte mevcut malzemeden bir sahne ve kurgu çıkarır. İkinci örnekte editör aynı sahne üzerinde değişiklik yapar. Skill, liderin eski ve yeni teslimin ilgili karelerini karşılaştırmasını ister. [Ekip rolleri ve iş devri](ofis-ekibi/SKILL.md)

Görsel veya video brief’inde kullanım amacı belirsizse ekip organik paylaşım mı, ücretli reklam mı istediğini sorar. Reklamda önce hesap ve marka uygunluğu kontrol edilir, ardından kampanya hedefi ve CTA seçilir. [Reklam stratejisi](ofis-ekibi/references/reklam-stratejisi.md)

Senarist her özgün reklamın ilk görüntüsünü, açılışını (hook) ve ürün faydasını kampanya planına yazar. Editör, kadraj ve CTA varyantlarını üretmeden önce her ana MP4’ü izler ve sesli filmi baştan sona dinler. Revizede ekip aynı kusuru diğer filmlerde de arar ve kampanya planındaki kararlarla teslim bağlantılarını günceller.

## Ekipler ve kullandıkları araçlar

Görevi kendi cümlenle ver. Ekip lideri, istenen teslime göre Codex alt ajanlarını seçer. Örneğin şu işlerde farklı roller devreye girer.

- **İki reklam başlığı** için stratejist marka dosyasını hazırlar, senarist başlıkları yazar. Marka dosyası hazırsa senarist doğrudan kullanır.
- **Ücretli bir Reels reklamı** için reklam uzmanı yerleşimi ve süreyi belirler. Senarist açılışı yazar, sanat yönetmeni görsel dili seçer, video üreticisi sahneleri hazırlar ve editör filmi teslim eder.
- **“Kapanıştaki logoyu büyüt”** dediğinde lider aynı sohbetten editöre döner. Editör önceki kaynak sahneyi açar, yeni MP4’ü ayrı kaydeder ve kapanışı ilk teslimle karşılaştırır.

| Rol | Kullandığı skill, araç veya kaynak | Kime ne teslim eder? |
| --- | --- | --- |
| Ekip lideri | `ofis-ekibi`, Codex alt ajanları, çok aşamalı videolarda gerekirse `openmontage` | Uzmanlara brief ve kaynak dosyalarını verir. Son çıktıyı kontrol edip sohbette sana teslim eder. |
| Araştırmacı | Proje dosyaları, onaylı marka malzemeleri ve ürün ya da pazar hakkında doğrulanabilir kaynaklar | Stratejiste kaynaklarıyla birlikte ürün iddialarını, hedef kitle bulgularını ve açık soruları verir. |
| Stratejist / kreatif direktör | `product-marketing`, `.agents/product-marketing.md` | Senariste hedef kitleyi, ana vaadi, eylem çağrısını ve bunların dayandığı marka dosyasını verir. |
| Senarist / metin yazarı | `ad-creative`, proje marka dosyası ve kampanya brief’i | Statik reklamda tasarımcıya başlık ve ilan metnini, videoda üretici ve editöre açılışı, ekran yazılarını ve sahne sürelerini verir. |
| Tasarımcı / sanat yönetmeni | Onaylı logo ve görseller, arayüz tanıtımında `video-shotcraft`, belirli bir film stili için lisansı uygunsa `lemo-opuscar` | Üreticiye veya editöre seçilen görselleri, kadrajı ve yerleşimi verir. |
| Video üreticisi | Hareketli yazı ve reklam sahnesinde `hyperframes` ve `hyperframes-cli`, ürün veya arayüz tanıtımında `video-shotcraft` ile React ve Remotion | Editöre sahne kliplerini ve sonradan düzenlenebilen kaynakları verir. |
| Hareketli grafik uzmanı | `claude-animation-skills` | Rota, veri grafiği veya ürünün parçalarına ayrılışını gösteren animasyonu hazır klip olarak editöre verir. |
| Kurgu editörü | Kesim ve altyazıda `video-use`, revizede ilk teslimin kaynak projesi, kare kontrolünde `video_kareleri.py` ve FFmpeg | Sesi, süreyi ve değişen kareleri kontrol eder. Lidere MP4’ü ve düzenlenebilir kaynağı verir. |
| Reklam uzmanı / medya satın almacı | Kampanya brief’i, mecranın yerleşim ve ölçü gereksinimleri, varsa kampanya performans verileri | Üretimden önce ekibe format ve varyant ihtiyacını, teslimde sana hedefleme, bütçe ve ölçüm planını verir. |

## Kullanılan araçlar

Kurucu aşağıdaki projeleri belirli Git sürümlerinden indirir. Her projenin kendi lisans ve kullanım koşulları geçerlidir. [Sabitlenmiş kaynak sürümleri](ofis-ekibi/resources/repos.json)

| Araç | Ekip hangi iş için kullanır? |
| --- | --- |
| [product-marketing ve ad-creative](https://github.com/coreyhaines31/marketingskills) | Proje marka bilgisini kaydetmek ve bu bilgiyle reklam metni üretmek |
| [video-use](https://github.com/browser-use/video-use) | Mevcut çekimleri kesmek ve altyazı işlemek |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Marka malzemelerinden hareketli yazılar ve düzenlenebilir reklam sahneleri hazırlamak |
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | React ve Remotion ile ürün ve arayüz videoları üretmek |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Çok sahneli bir videonun storyboard ve üretim aşamalarını yürütmek |
| [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Seçilen stilin kullanım koşullarına göre film sahneleri tasarlamak |
| [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | Rota, grafik ve parçalarına ayrılmış ürün animasyonları hazırlamak |
