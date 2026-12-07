# Ofis Ekibi

Ofis Ekibi, Codex’te tek sohbetten kreatif üretim ve revizyon yönetmeye yarayan bir skill. Ana ajan brief’i okur, iş için gereken uzmanları seçer ve bir ajanın ürettiği dosyayı sonraki ajana devreder. Projenin Codex sohbetinde ilk görevi `$ofis-ekibi` ile ver. Ekip gereken rolleri arka planda seçer. Revize için aynı sohbete yalnızca değiştirmek istediğin şeyi yaz.

## Mac’te kurulum

[Mac kurulum ZIP’ini indir](https://github.com/emreetosunn/ofis-ekibi/releases/latest/download/Ofis-Ekibi-Mac.zip), arşivi aç ve `Ofis-Ekibini-Kur.command` dosyasına çift tıkla. Kurucu gerekli bağımlılıkları yükler, React ve Remotion ile kısa bir MP4 üretir ve ilk ve son karedeki hareketi kontrol eder. Ardından Codex’i yeniden açıp bir sohbette `$ofis-ekibi` yaz.

İlk kurulum internet bağlantısı gerektirir. Apple Silicon üzerinde denenmiştir. Yerel render testi için API anahtarı gerekmez. İsteğe bağlı bulut üretimi ve seslendirme, seçtiğin servise erişim gerektirebilir. [Kurulum ayrıntıları](ofis-ekibi/KURULUM.md)

## Örnek kullanım

> $ofis-ekibi Bu klasördeki ürün fotoğrafı, logo ve onaylı metinden 8 saniyelik dikey bir ürün tanıtımı hazırla. Logoyla kapat. MP4’ü ve düzenlenebilir sahneyi teslim et.

Stratejist işe seçili müşteri klasöründeki `.agents/product-marketing.md` ile başlar. Dosya eksikse onaylı kaynaklardan bir taslak çıkarır. Marka bilgisi sonraki sohbetlerde aynı projeden okunur. Tek kampanyaya ait fikirler işin brief’inde kalır. Reklam metnini hazırlayan senarist `ad-creative` kullanarak marka dosyasını sahnelere ve ekran metnine dönüştürür. [Pazarlama modüllerinin kaynağı](https://github.com/coreyhaines31/marketingskills)

İlk teslimden sonra aynı sohbette revize verebilirsin.

> Son karede logoyu biraz büyüt. Süreyi, metni ve önceki hareketleri koru. Yeni sürümü ayrı kaydet.

Ekip, ilk örnekte mevcut malzemeden bir sahne ve kurgu çıkarır. İkinci örnekte editör aynı sahne üzerinde değişiklik yapar. Skill, liderin eski ve yeni teslimin ilgili karelerini karşılaştırmasını ister. [Ekip rolleri ve iş devri](ofis-ekibi/SKILL.md)

## Kullanılan araçlar

Kurucu aşağıdaki projeleri belirli Git sürümlerinden indirir. Her projenin kendi lisans ve kullanım koşulları geçerlidir. [Sabitlenmiş kaynak sürümleri](ofis-ekibi/resources/repos.json)

| Araç | Ekip hangi iş için kullanır? |
| --- | --- |
| [video-use](https://github.com/browser-use/video-use) | Mevcut çekimleri kesmek ve altyazı işlemek |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Marka malzemelerinden hareketli yazılar ve düzenlenebilir reklam sahneleri hazırlamak |
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | React ve Remotion ile ürün ve arayüz videoları üretmek |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Çok sahneli bir videonun storyboard ve üretim aşamalarını yürütmek |
| [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Seçilen stilin kullanım koşullarına göre film sahneleri tasarlamak |
| [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | Rota, grafik ve parçalarına ayrılmış ürün animasyonları hazırlamak |
