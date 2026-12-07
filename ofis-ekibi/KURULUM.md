# Ofis Ekibi · Mac kurulumu

1. ZIP’in tamamını aç ve `Ofis-Ekibini-Kur.command` dosyasına çift tıkla. Terminal’den de `bash Ofis-Ekibini-Kur.command` çalışır.
2. İlk kurulumda internet gerekir. Kurucu eksik sistem araçları için Homebrew kullanır. Yeni bir Mac’te macOS yönetici parolası veya geliştirici araçlarının kurulmasını isteyebilir.
3. “Kurulum tamamlandı” yazısını görünce Codex’i yeniden aç. Projenin Codex sohbetinde örneğin `$ofis-ekibi Bu ürün için iki reklam başlığı yaz.` yaz. Revizeyi aynı sohbete normal mesaj olarak gönder. Test videosu `~/.local/share/ofis-ekibi/v1/kurulum-testi.mp4` içinde.

Önceki bir sürüm kuruluysa güncel ZIP’teki başlatıcıyı tekrar çalıştır. v0.2 stratejist için `product-marketing`, senarist için `ad-creative` modüllerini de kurar. Her şirket kendi proje kökündeki `.agents/product-marketing.md` dosyasını kullanır.

Paket altı video aracını sabitlenmiş kaynak sürümlerinden kurar. HyperFrames’in CLI rehberi de ayrı bir skill olarak görünür. React, React DOM, Remotion, Chromium, FFmpeg ve araçların temel Python/Node bağımlılıkları kurulur. Kontrol sahnesi React ile 24 kare üretilir. Kurucu ilk ve son kareyi çözerek hareketi doğrular. Aynı adlı mevcut skill’ler değiştirilirken önceki kopyaları kurulum dizininin `yedekler` klasörüne alınır.

Codex oturumunu yeni Mac’te kendin açabilirsin. Yerel test API anahtarı gerektirmez. Bulut üzerinden seslendirme veya üretim için ilgili servis hesabını ayrıca bağla. İsteğe bağlı yerel ses modelleri için animasyon aracının `kit/setup.sh --voice` kurulumu kullanılabilir.
