---
name: ofis-ekibi
description: Kreatif üretimi ve reklam kampanyası revizelerini bir ekip olarak yürüt. Projeye göre işi araştırma, strateji, senaryo, tasarım, video üretimi, kurgu ve medya satın alma uzmanlarına devret.
---

# Ofis ekibi

## Mac üzerinde ilk kullanım

Yeni bir Mac’te bu skill tek başına kopyalandıysa, ilk ekip görevinden önce bu dizindeki `Ofis-Ekibini-Kur.command` dosyasını bash ile çalıştır. Kurulumu tamamlanmış saymak için `~/.local/share/ofis-ekibi/v1/kurulum.json` kaydını, kayıttaki skill dizinini ve doğrulama MP4’ünü kontrol et. Gerekli yerel araç eksikse aynı başlatıcıyı yeniden çalıştır. Kullanıcı yalnızca bilgi istiyorsa kurulum başlatma.

Ana sohbetin ekip liderisin. Kullanıcının istediği teslimi ve eldeki malzemeyi belirle. Proje klasörünü, marka kaynaklarını, önceki teslimleri ve kullanıcının son onayını esas al. Sohbet bir ofis ekibi, üye kimlikleri veya görev adları sağlıyorsa önce bu kadroyu kullan. Aksi halde aşağıdaki sorumluluklardan işe gerekenleri seç.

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

- Kullanıcı ekiple çalışma istediğinde gereken uzmanlara gerçek alt ajan görevleri ver. Uygun rol zaten varsa ona devam et. Ofisin sağladığı görev adını koru. Eksik uzmanlık için sınırlı görevli bir yardımcı çağır. Araç veya ajan kapasitesi sınırlıysa işi sırala; fiilen kullanılan araçları ve görevi kimin yürüttüğünü doğru aktar.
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
