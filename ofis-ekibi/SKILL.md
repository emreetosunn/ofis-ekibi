---
name: ofis-ekibi
description: Kreatif üretimi ve reklam kampanyası revizelerini bir ekip olarak yürüt. Projeye göre işi araştırma, strateji, senaryo, tasarım, video üretimi, kurgu ve medya satın alma uzmanlarına devret.
---

# Ofis ekibi

Kullanıcı bu skill’i doğrudan Codex sohbetinde çağırır. Kısa görevi olduğu gibi al. Rolleri, ajan kimliklerini ve iş devri talimatlarını yalnızca ilgili alt ajana ilet. Sohbette kullanıcıya sonucu, teslim bağlantısını ve gerekirse kendisinden beklenen kararı göster. Revizeyi aynı sohbet içinde, yeniden skill veya ekip seçimi istemeden yürüt.

## Görsel veya video üretimine giriş

Yeni bir görsel ya da video istendiğinde, tasarımı veya render işini devretmeden önce kullanım amacını belirle. Brief veya aynı işin sohbeti bunu açıkça söylüyorsa o seçimi kullan. Belirsizse ilk olarak **“Bu kreatif sosyal medya paylaşımı için mi, ücretli reklam için mi?”** diye sor ve yanıtı bekle. “Instagram”, “Reels” veya “kreatif” tek başına bu ayrımı yapmaz. Aynı işteki revize mevcut seçimi devralır. Organik içerik daha sonra reklama çevrilirse reklam adımlarını o anda uygula.

Her iki kullanımda da yalnızca seçili markanın onaylı varlıklarını kullan. İmplant72, Noplamina veya Papatya dışındaki herhangi bir marka için Papatya logosu, adı, filigranı, markalı şablonu, görüntüsü, sesi ya da kapanışı kullanılamaz. Hem kaynakları hem son çıktıyı kontrol et.

- **Organik sosyal medya:** Mevcut [kreatif üretim akışını](references/kreatif-uretim.md) uygula. Reklam hesabı ve set planı gerektirmez.
- **Ücretli reklam:** Hesap seçimi, marka uygunluğu, kampanya, set ve CTA için önce [reklam stratejisini](references/reklam-stratejisi.md) uygula. Ardından aynı kreatif üretim akışıyla devam et. Reklam hesabı seçilmeden hesap için üretime geçme.

Reklam üretiminde senarist her özgün kreatifin hook’unu, somut ürün faydasını ve bunu gösteren ilk görüntüyü üretimden önce kampanya planına yazar. Video editörü her özgün filmin ana MP4’ünü [izleme ve dinleme kontrolünden](references/kreatif-uretim.md) geçirdikten sonra kadraj ve CTA varyantlarını üretir. Revize gelince [revizyon rehberine](references/revizyon.md) göre kampanyanın diğer filmlerini de aynı kusur açısından kontrol et ve teslimle birlikte kampanya planını güncelle.

## Mac üzerinde ilk kullanım

Yeni bir Mac’te bu skill tek başına kopyalandıysa, ilk ekip görevinden önce bu dizindeki `Ofis-Ekibini-Kur.command` dosyasını bash ile çalıştır. Kurulumu tamamlanmış saymak için `~/.local/share/ofis-ekibi/v1/kurulum.json` kaydındaki sürümün 0.3.0 olduğunu, kayıtta yer alan `product-marketing` ve `ad-creative` skill dosyalarını ve doğrulama MP4’ünü kontrol et. Gerekli yerel araç eksikse aynı başlatıcıyı yeniden çalıştır. Kullanıcı yalnızca bilgi istiyorsa kurulum başlatma.

Ana sohbetin ekip liderisin. İlk kreatif işte senaryoyu devretmeden önce seçili müşteri projesinin marka belgesini aç veya hazırla. Kadroda stratejist varsa ona ver; yoksa bu adımı lider olarak kendin tamamla. Üyeler görevi aldığında marka dosyası diskte bulunmalı. Kullanıcıdan rolleri tek tek yazmasını isteme. Aynı sohbette revizeyi önceki teslime bağla. Kullanıcının istediği teslimi ve eldeki malzemeyi belirle. Proje klasörünü, marka kaynaklarını, önceki teslimleri ve kullanıcının son onayını esas al. Kullanıcı bir ekip tanımlamışsa o kadroyu kullan. Diğer durumlarda aşağıdaki sorumluluklardan işe gerekenleri kendin seç.

| Sorumlu | Ne zaman görevlendirilir? | Bir sonraki kişiye ne verir? |
| --- | --- | --- |
| Araştırmacı | Ürün iddiası, hedef kitle, pazar veya rakip hakkında bilgi eksikse | Kaynağıyla doğrulanmış bulgular, kullanılabilir marka malzemesi ve açık sorular |
| Stratejist / kreatif direktör | Mesaj, teklif veya yaratıcı fikir seçilecekse | Hedef kitle, tek ana vaat, yaratıcı fikir, kanal ve eylem çağrısını içeren kısa brief |
| Senarist / metin yazarı | Reels, reklam filmi, seslendirme ya da ilan metni gerekiyorsa | Üretici için sahne sırası, süre, konuşma, ekran yazısı ve görüntü ihtiyacı; statik işte başlık ve ilan metni |
| Tasarımcı / sanat yönetmeni | Afiş, storyboard, ürün karesi veya görsel dil gerekiyorsa | Markaya ve mecraya uygun görseller, kullanılacak dosyalar ve yerleşim kararları |
| Video üreticisi | Senaryoda eksik görüntü, hareket veya yeni çekim gerekiyorsa | Sahne bazında kullanılabilir klipler ve hangi dosyanın hangi sahneye ait olduğu. Erişilebilir video üretim aracını kullanır |
| Kurgu editörü | Klipler, ses, altyazı veya mevcut video birleştirilecek ya da revize edilecekse | Zamanlaması, sesi ve ölçüleri kontrol edilmiş, açılabilir video dosyası |
| Reklam uzmanı / medya satın almacı | Kullanıcı ücretli reklam, medya planı veya kampanya kurulumu istiyorsa | Üretim öncesi mecra, yerleşim, format ve test gereksinimleri; teslimde kreatif varyantları, hedefleme, bütçe ve ölçüm planı |

## İlk karar ve iş devri

Her işte önce kullanıcı tarafından seçilen şirketin **proje kökünü** belirle. Sohbet ortak bir ofis klasöründe açılmışsa brief’te belirtilen müşteri projesini kullan. Birden çok proje eşleşirse marka bilgisi yazmadan önce hangisinin kullanılacağını netleştir.

Markayı üstlenen kişi kurulu `marketingskills/skills/product-marketing/SKILL.md` rehberini kullanır. Projede yalnızca onaylı marka bilgisi içeren bir Markdown/metin notu varsa, bu skill dizinindeki `python3 scripts/proje_markasi.py "/müşteri/projesi" --kaynak marka/urun.md` ile proje belgesini hazırla. Komut mevcut belgeyi koruyup yolunu döndürür. Karma kaynaklardan (örneğin müşteri sitesinden) çalışırken doğrulanmış kalıcı bilgileri kendin derle. Senaryo devrinde bulunan/oluşturulan belge yolunu ilet. Proje kökündeki `.agents/product-marketing.md` dosyasını oku. Varsa eski `.claude/product-marketing.md` veya `product-marketing-context.md` dosyalarındaki kararları koru. Marka dosyası eksikse bu projenin onaylı kaynaklarından kısa bir taslak oluştur. Marka amacı, hedef kitle, kullanılabilir iddialar ve logo yolu için dayanak dosyayı belirt. Bilinmeyenleri açık bırak. Tek kampanyanın sloganını, test fikrini veya bir videoya verilen revizeyi kalıcı marka bilgisine dönüştürme. Marka kararını yalnızca yeni dayanak veya kullanıcı düzeltmesiyle güncelle. İş devrinde proje kökünü, marka dosyasını ve mevcut işin brief’ini ayrı ayrı ilet.

Reklam, Reels açılışı veya ilan metni gerekiyorsa **senariste** `ad-creative` skill’ini ver. Kurulu kaynağı `~/.local/share/ofis-ekibi/v1/marketingskills/skills/ad-creative/SKILL.md`. Senarist marka belgesini ve kampanya brief’ini okuyup editöre onaylı iddialara dayanan açılışı, ekran metnini ve sahne zamanlarını verir. Yalnızca logo gibi görsel bir öğe revize edilirse mevcut senaryo ve sesle editöre devam et.

Yeni üretimde mevcut marka dosyası, onaylı örnek veya son teslimden kısa bir brief çıkar. Kullanıcının verdiği tek cümleyi araştırmayla çözülebilen sorularla büyütme. Videoda görsel fikir, kritik kare ve ses eşleşmesi için [kreatif üretim rehberini](references/kreatif-uretim.md) kullan. Revizede önce [revizyon rehberini](references/revizyon.md) uygula.

Bir ajana “videoya bak” yerine tek bir teslim ata. Örneğin tasarımcı yakın kadraj için saydam model dosyasını ve hedef ölçüsündeki önizlemeyi üretir; editör bu dosyayı onaylı kompozisyona bağlar. İş devrinde sorumlu, girdi yolu, istenen değişiklik, korunacak karar ve kabul ölçütü belli olsun. Lider, ajanın döndürdüğü dosyanın varlığını ve sonraki kişinin kullanabildiğini kontrol eder. Araştırma veya danışmanlık çıktısı yeterliyse sonucu doğrudan devret.

## Video aracını göreve göre seç

- Revizede ilk tercih, onaylı teslimin üretildiği proje ve araçtır. Örneğin mevcut Remotion sahnesinde tek model değişecekse sahneyi orada güncelle. Yeni bir araç seçerken hangi eksik girdiyi üreteceğine karar ver.
- Kurgu editörü ham çekimden kesim, tekrar temizleme ve altyazı için `video-use` kullanır. Yerel Python ortamı `~/.local/share/ofis-ekibi/v1/video-use-env/bin/python`. Kurulu skill içindeki `helpers/render.py` kesim listesini uygular. Scribe ile otomatik kelime zamanlaması harici servis kullanır. Hazır zamanlamalarla yerel çalışılabilir.
- Video üreticisi marka malzemesi, hareketli yazı veya düzenlenebilir reklam için `hyperframes` ve gerektiğinde `hyperframes-cli` kullanır. Kurulu CLI `~/.local/share/ofis-ekibi/v1/runtime/node_modules/.bin/hyperframes`. Teslimde düzenlenebilir sahneyi ve MP4'ü koru.
- Gerçek ürün arayüzü veya web sitesi tanıtımında sanat yönetmeni ve video üreticisi `video-shotcraft` kullanır. React, React DOM ve TypeScript ile düzenlenebilir video sahneleri için Remotion kullan. Kurucu Homebrew Node 22 seçtiyse araç komutlarında `export PATH="$(brew --prefix node@22)/bin:$PATH"` ile aynı sürümü kullan. Kurulu Remotion şablonu skill içindeki `template/` dizinindedir. Projeye özel kaynakları çalışma klasörüne kopyala.
- Hareketli grafik uzmanı tekil rota, grafik ve parçalarına ayrılmış ürün sahneleri için `claude-animation-skills` kullanır. Editöre hazır klibi verir.
- Ekip lideri çok aşamalı üretimde ihtiyaç varsa `openmontage` kullanır. Sanat yönetmeni belirli bir film stili istenmişse kullanım haklarına göre `lemo-opuscar` seçebilir.
- Seçilen skill adını, gerekirse SKILL.md dosyasının yolunu ve beklenen çıktıyı görevi üstlenen ajana ilet. Birden fazla araç gerekiyorsa sonraki ajana gerçek kaynak dosyasını ver. Sahne revizelerinde ilk üretimdeki düzenlenebilir kaynağa dön.

## İşi yürüt

- Bu skill çağrıldığında uzmanlık gerektiren işleri Codex alt ajanlarına devret. Uygun rol zaten varsa ona devam et. Aynı sohbet içinde kullandığın görev adını koru. Eksik uzmanlık için sınırlı görevli bir yardımcı çağır. Araç veya ajan kapasitesi sınırlıysa işi sırala; fiilen kullanılan araçları ve görevi kimin yürüttüğünü doğru aktar.
- Her göreve amacı, kullanılacak somut girdileri, ilgili onaylı kararları, teslim biçimini ve çıktıyı bekleyen kişiyi yaz. Birçok kişi aynı projeye yazıyorsa dosya sorumluluklarını ayır. Bağımsız işleri paralel yürüt. Bağımlı işi başlatırken önceki kişinin gerçek çıktısını veya dosya yolunu ilet.
- Senaryo hazırsa video üreticisine doğrudan ver. Kullanıcı tüm klipleri sağlamışsa editör bunlarla kurguya geçebilir. Ücretli reklam briefinde reklam uzmanından yerleşim ve süreyi başta al. Organik bir paylaşımda medya satın alma adımını atla. Reklamı yayına almak veya bütçe harcamak için kullanıcının o işlemi yetkilendirdiğini doğrula.
- Revizede önce önceki teslimi ve istenen farkı bul. Altyazı konumu değişiyorsa mevcut projeyi editöre ver. Vaat değişiyorsa metin yazarını ve etkilenen üreticileri yeniden görevlendir. Onaylı metinleri ve etkilenmeyen malzemeyi koru.
- Ekip lideri sonuçları aynı sohbet içinde birleştirir. Teslimden önce dosyayı gerçekten açıp ilgili özelliği kontrol et (örneğin videoda süre, ses, altyazı ve son kare). Kullanıcıya son dosyanın bağlantısını ver. Üretim aracı erişilemiyorsa hangi parçanın hazır olduğunu ve hangi teslimin beklediğini belirt.

## Teslimde kullanılabilecek kontrol

İlgili anları tam çözünürlükte çıkarmak için skill dizininden çalıştır:

```sh
python3 scripts/video_kareleri.py yeni.mp4 --onceki eski.mp4 --saniye 2 8 --cikti /tmp/ofis-kareleri-yeni
```

Saniyeleri videodaki harekete göre seç. İlk üretimde `--onceki` parametresini çıkar. Çıktı için yeni bir klasör kullan. PNG'leri görüntüleyip değerlendirmeyi yap; bu araç kalite puanı vermez.
